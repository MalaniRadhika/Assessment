from sqlalchemy import text


def bm25_search(
    db,
    corpus_id: str,
    query: str,
    top_k: int = 10
):

    sql = text("""
        SELECT
            id,
            document_id,
            page_number,
            chunk_text,

            ts_rank(
                to_tsvector(
                    'english',
                    chunk_text
                ),
                plainto_tsquery(
                    'english',
                    :query
                )
            ) AS score

        FROM document_chunks

        WHERE corpus_id = :corpus_id

        ORDER BY score DESC

        LIMIT :top_k
    """)

    result = db.execute(
        sql,
        {
            "query": query,
            "corpus_id": corpus_id,
            "top_k": top_k
        }
    )

    docs = []

    for row in result.mappings():

        docs.append({
            "id": row["id"],
            "document_id": row["document_id"],
            "page_number": row["page_number"],
            "content": row["chunk_text"]
        })

    return docs