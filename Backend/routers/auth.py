


from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

# -------------------------
# DB / MODELS
# -------------------------
from database import get_db
from models.user import User
from models.corpus import Corpus
from models.document import Document
from models.chat_session import ChatSession
from models.chat_message import ChatMessage

# -------------------------
# SCHEMAS
# -------------------------
from schemas.auth_schema import (
    RegisterSchema,
    LoginSchema,
    CorpusCreate,
    ChatRequest
)

# -------------------------
# SECURITY
# -------------------------
from utils.security import (
    hash_password,
    verify_password,
    create_access_token
)

from utils.security_auth import get_current_user

# -------------------------
# SERVICES
# -------------------------
from services.pdf_service import save_pdf, extract_pdf_pages
from services.chunk_service import create_chunks, create_embeddings
from services.vector_service import store_chunks




# -------------------------
# ROUTER
# -------------------------
router = APIRouter(prefix="/auth", tags=["Auth"])


# =====================================================
# AUTH - REGISTER
# =====================================================
@router.post("/register")
def register(body: RegisterSchema, db: Session = Depends(get_db)):

    existing = db.query(User).filter(User.username == body.username).first()

    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(
        username=body.username,
        password_hash=hash_password(body.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "registered",
        "user_id": user.id
    }


# =====================================================
# AUTH - LOGIN
# =====================================================
@router.post("/login")
def login(body: LoginSchema, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.username == body.username).first()

    if not user or not verify_password(body.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": str(user.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username
        },
        "corpus": [
            {"id": c.id, "name": c.name}
            for c in user.corpus
        ]
    }


# =====================================================
# CORPUS - LIST
# =====================================================
@router.get("/corpus")
def get_user_corpus(
    user: User = Depends(get_current_user),
):
    return [{"id": c.id, "name": c.name} for c in user.corpus]


# =====================================================
# CORPUS - CREATE
# =====================================================
@router.post("/corpus")
def create_corpus(
    body: CorpusCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    name = body.name.strip()

    existing = db.query(Corpus).filter(
        Corpus.name == name,
        Corpus.user_id == user.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Corpus already exists")

    corpus = Corpus(name=name, user_id=user.id)

    db.add(corpus)
    db.commit()
    db.refresh(corpus)

    return {"id": corpus.id, "name": corpus.name}


# =====================================================
# CORPUS - DELETE
# =====================================================
@router.delete("/corpus/{corpus_id}")
def delete_corpus(
    corpus_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    corpus = db.query(Corpus).filter(
        Corpus.id == corpus_id,
        Corpus.user_id == user.id
    ).first()

    if not corpus:
        raise HTTPException(status_code=404, detail="Corpus not found")

    db.delete(corpus)
    db.commit()

    return {"message": "Corpus deleted", "id": corpus_id}


# =====================================================
# CORPUS - DETAILS
# =====================================================
@router.get("/corpus/{corpus_id}")
def get_corpus_data(
    corpus_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    corpus = db.query(Corpus).filter(
        Corpus.id == corpus_id,
        Corpus.user_id == user.id
    ).first()

    if not corpus:
        raise HTTPException(status_code=404, detail="Corpus not found")

    documents = db.query(Document).filter(
        Document.corpus_id == corpus_id
    ).all()

    session = db.query(ChatSession).filter(
        ChatSession.corpus_id == corpus_id,
        ChatSession.user_id == user.id
    ).first()

    chat_history = []

    if session:
        messages = db.query(ChatMessage).filter(
            ChatMessage.session_id == session.id
        ).order_by(ChatMessage.id).all()

        chat_history = [
            {"role": m.role, "message": m.message}
            for m in messages
        ]

    return {
        "corpus_id": corpus.id,
        "name": corpus.name,
        "documents": [
            {
                "id": d.id,
                "filename": d.filename,
                "file_url": d.file_url
            }
            for d in documents
        ],
        "chat_history": chat_history
    }


# =====================================================
# UPLOAD PDF
# =====================================================
@router.post("/corpus/{corpus_id}/upload")
def upload_pdf(
    corpus_id: str,
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    corpus = db.query(Corpus).filter(
        Corpus.id == corpus_id,
        Corpus.user_id == user.id
    ).first()

    if not corpus:
        raise HTTPException(status_code=404, detail="Corpus not found")

    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF allowed")

    existing = db.query(Document).filter(
        Document.corpus_id == corpus_id,
        Document.filename == file.filename
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="File already exists")

    pdf_path = save_pdf(file)

    document = Document(
        corpus_id=corpus_id,
        filename=file.filename,
        file_url=pdf_path
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    pages = extract_pdf_pages(pdf_path)
    print("PAGES:")
    for p in pages:
        print(
            f"Page={p['page']} "
            f"Length={len(p['text'])}"
        )
    chunks = create_chunks(pages)
    print("CHUNKS:")
    for chunk in chunks:
        print(chunk["content"][:200])
    embedded = create_embeddings(chunks)


    preview_chunks = []

    for chunk in chunks[:5]:
        preview_chunks = [
            {
                "page_number": c["page_number"],
                "chunk_index": c["chunk_index"],
                "content": c["content"][:300]
            }
            for c in chunks[:5]
        ]

    store_chunks(
        db=db,
        corpus_id=corpus_id,
        document_id=document.id,
        filename=document.filename,
        embedded_chunks=embedded
    )

    return {
        "message": "Upload success",
        "document_id": document.id,
        "chunks": len(embedded),
        "preview_chunks": preview_chunks
    }





from services.workflow import app_graph
@router.post("/chat")
def chat(
    req: ChatRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    session = (
        db.query(ChatSession)
        .filter(
            ChatSession.user_id == user.id,
            ChatSession.corpus_id == req.corpus_id
        )
        .first()
    )

    if not session:
        session = ChatSession(
            user_id=user.id,
            corpus_id=req.corpus_id
        )

        db.add(session)
        db.commit()
        db.refresh(session)

    result = app_graph.invoke(
        {
            "user_id": str(user.id),
            "session_id": str(session.id),
            "corpus_id": req.corpus_id,
            "query": req.query
        },
        config={
            "configurable": {
                "db": db
            }
        }
    )


 

    print("RESULT KEYS =", result.keys())
    print("RESULT =", result)

    return {
        "answer": result["answer"],
        "citations": result["citations"],
        "retrieved_chunks": result["retrieved_chunks"]
       
    }