from models.document_embeddings import DocumentEmbedding
from services.chunk_service import create_embedding


def vector_search(
    db,
    corpus_id: str,
    query: str,
    top_k: int = 10
):

    query_embedding = create_embedding(query)

    results = (
        db.query(DocumentEmbedding)
        .filter(
            DocumentEmbedding.corpus_id == corpus_id
        )
        .order_by(
            DocumentEmbedding.embedding.cosine_distance(
                query_embedding
            )
        )
        .limit(top_k)
        .all()
    )

    docs = []

    for row in results:

        docs.append({
            "id": row.id,
            "document_id": row.document_id,
            "filename": row.filename,
            "page_number": row.page_number,
            "content": row.content
        })

    return docs