from sqlalchemy import text


def search_chunks(
    db,
    corpus_id,
    query_embedding,
    document_name=None,
    top_k=10
):

    sql = """
        SELECT
            de.content,
            de.filename,
            de.page_number,
            de.chunk_index,
            de.embedding <=> CAST(:embedding AS vector) AS distance
        FROM document_embeddings de
        WHERE de.corpus_id = :corpus_id
    """

    params = {
        "corpus_id": corpus_id,
        "embedding": str(query_embedding),
        "top_k": top_k
    }

    # Optional document filter
    if document_name:

        sql += """
            AND LOWER(de.filename) = LOWER(:document_name)
        """

        params["document_name"] = document_name

    sql += """
        ORDER BY de.embedding <=> CAST(:embedding AS vector)
        LIMIT :top_k
    """

    result = db.execute(
        text(sql),
        params
    )

    rows = result.fetchall()

    return [
        {
            "content": row.content,
            "filename": row.filename,
            "page_number": row.page_number,
            "chunk_index": row.chunk_index,
            "score": float(row.distance)
        }
        for row in rows
    ]