
from models.chat_session import ChatSession
from models.chat_message import ChatMessage
from services.llm_service import llm
def validate_session(state,config):
    db= config["configurable"]["db"]

    session =( db.query(ChatSession).filter(ChatSession.id == state["session_id"],
                                           ChatSession.user_id==state["user_id"],
                                           ChatSession.corpus_id == state["corpus_id"]).first()
    )
    if not session:
        raise Exception("Invalid session")
    
    return {}


def load_history(state, config):

    db = config["configurable"]["db"]

    messages = (
        db.query(ChatMessage)
        .filter(
            ChatMessage.session_id ==
            state["session_id"]
        )
        .order_by(
            ChatMessage.created_at.asc()
        )
        .limit(20)
        .all()
    )

    history = []

    for msg in messages:

        history.append({
            "role": msg.role,
            "message": msg.message
        })

    return {
        "chat_history": history
    }

def should_rewrite(state):

    history = state.get("chat_history", [])

    prompt = f"""
Previous Conversation:
{history}

Current Question:
{state['query']}

Does the current question require previous conversation
to understand it?

Examples:

"What is his experience?"
"Tell me more about that"
"When did he join?"

=> YES

"What is Python?"
"What is React?"

=> NO

Answer ONLY YES or NO.
"""

    response = llm.invoke(prompt)

    return {
        "use_rewrite": response.content.strip().upper() == "YES"
    }




def rewrite_query(state):

    history = "\n".join([
        f"{m['role']}:{m['message']}"
        for m in state["chat_history"]
    ])

    prompt = f"""
Convert question into standalone form.

History:
{history}

Question:
{state['query']}
"""

    result = llm.invoke(prompt)
    print("result.content : ",result.content)

    return {
        "rewritten_query":
        result.content
    }




# node 4
from services.retrieval import vector_search 
def vector_node(state,config):
    db=config["configurable"]["db"]
    query = (
        state["rewritten_query"]
        if state.get("rewritten_query")
        else state["query"]
    )

    docs = vector_search(
        db=db,
        corpus_id=state["corpus_id"],
        query=query,
        top_k=10
    )
    print("node 4: ",docs)
    return {
        "vector_docs": docs
    }

# node 5

from services.bm25 import bm25_search


def bm25_node(
    state,
    config
):

    db = config["configurable"]["db"]

    query = (
        state["rewritten_query"]
        if state.get("rewritten_query")
        else state["query"]
    )

    docs = bm25_search(
        db=db,
        corpus_id=state["corpus_id"],
        query=query,
        top_k=10
    )

    return {
        "bm25_docs": docs
    }

# node 6
def merge_node(state):

    docs = (
        state["vector_docs"]
        + state["bm25_docs"]
    )

    seen = set()

    merged = []

    for doc in docs:

        if doc["id"] not in seen:

            merged.append(doc)

            seen.add(doc["id"])

    return {
        "merged_docs": merged
    }


# node 7
from sentence_transformers import CrossEncoder

reranker = CrossEncoder(
    "BAAI/bge-reranker-base"
)
def rerank_node(state):

    query = (
        state["rewritten_query"]
        if state.get("rewritten_query")
        else state["query"]
    )

    pairs = [
        (query, doc["content"])
        for doc in state["merged_docs"]
    ]

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(
            state["merged_docs"],
            scores
        ),
        key=lambda x: x[1],
        reverse=True
    )

    docs = [
        item[0]
        for item in ranked[:5]
    ]

    return {
        "reranked_docs": docs
    }

# node 8

def build_context_node(state):

    context = ""

    for doc in state["reranked_docs"]:

        context += f"""
Source: {doc.get('filename','Unknown')}
Page: {doc['page_number']}

{doc['content']}

-------------------
"""

    return {
        "context": context
    }


from services.llm_service import llm

def answer_node(state):

    prompt = f"""
Answer only from the provided context.

Context:
{state['context']}

Question:
{state['query']}
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }


def citation_node(state):
    print("citation_node called")

    citations = []

    seen = set()

    retrieved_chunks = []

    for doc in state["reranked_docs"]:

        key = (
            doc["document_id"],
            doc["page_number"]
        )

        if key not in seen:

            citations.append({
                "document_id": doc["document_id"],
                "filename": doc.get("filename"),
                "page_number": doc["page_number"]
            })

            seen.add(key)

        retrieved_chunks.append({
            "document_id": doc["document_id"],
            "filename": doc.get("filename"),
            "page_number": doc["page_number"],
            "content": doc["content"][:500]  # optional truncate
        })

        print("retrieved_chunks count =", len(retrieved_chunks))

    return {
        "citations": citations,
        "retrieved_chunks": retrieved_chunks
    }




def retrieved_chunks_node(state):

    chunks = []

    for doc in state["reranked_docs"]:

        chunks.append({
            "filename": doc.get("filename"),
            "page_number": doc["page_number"],
            "content": doc["content"]
        })

    return {
        "retrieved_chunks": chunks
    }






from models.chat_message import ChatMessage


def save_chat_node(
    state,
    config
):

    db = config["configurable"]["db"]

    user_msg = ChatMessage(
        session_id=state["session_id"],
        role="user",
        message=state["query"]
    )

    assistant_msg = ChatMessage(
        session_id=state["session_id"],
        role="assistant",
        message=state["answer"]
    )

    db.add(user_msg)
    db.add(assistant_msg)

    db.commit()

    return {}