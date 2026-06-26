from models.document_chunk import DocumentChunk 
from models.document_embeddings import DocumentEmbedding

def store_chunks(
    db,
    corpus_id,
    document_id,
    filename,
    embedded_chunks
):

    chunk_rows = []

    embedding_rows = []

    for chunk in embedded_chunks:

        db_chunk = DocumentChunk(
            corpus_id=corpus_id,
            document_id=document_id,
            page_number=chunk["page_number"],
            chunk_index=chunk["chunk_index"],
            chunk_text=chunk["content"]
        )

        db.add(db_chunk)

        db.flush()

        chunk_rows.append(db_chunk)

        embedding_rows.append(
            DocumentEmbedding(
                corpus_id=corpus_id,
                document_id=document_id,
                chunk_id=db_chunk.id,
                filename=filename,
                page_number=chunk["page_number"],
                chunk_index=chunk["chunk_index"],
                content=chunk["content"],
                embedding=chunk["embedding"]
            )
        )

    db.add_all(embedding_rows)

    db.commit()