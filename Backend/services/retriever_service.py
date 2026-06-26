# from langchain_core.retrievers import BaseRetriever
# from langchain_core.documents import Document
# from pydantic import Field

# from services.chunk_service import create_embedding
# from services.search_service import search_chunks
# class CorpusRetriever(BaseRetriever):

#     db: object = Field()
#     corpus_id: str = Field()

#     def _get_relevant_documents(
#         self,
#         query: str
#     ):
#         embedding = create_embedding(query)
#         rows = search_chunks(
#         db=self.db,
#         corpus_id=self.corpus_id,
#         query_embedding=embedding,
#         top_k=10
#         )
#         docs = []
#         for row in rows:

#             docs.append(
#                 Document(
#                     page_content=row["content"],
#                     metadata={
#                         "filename": row["filename"],
#                         "page": row["page_number"],
#                         "chunk": row["chunk_index"]
#                     }
#                 )
#             )

#         return docs

from typing import Optional

from langchain_core.retrievers import BaseRetriever
from langchain_core.documents import Document
from pydantic import Field

from services.chunk_service import create_embedding
from services.search_service import search_chunks


class CorpusRetriever(BaseRetriever):

    db: object = Field()
    corpus_id: str = Field()

    document_name: Optional[str] = Field(
        default=None
    )

    def _get_relevant_documents(
        self,
        query: str,
    ):

        embedding = create_embedding(query)

        rows = search_chunks(
            db=self.db,
            corpus_id=self.corpus_id,
            query_embedding=embedding,
            document_name=self.document_name,
            top_k=10,
        )

        docs = []

        for row in rows:

            docs.append(
                Document(
                    page_content=row["content"],
                    metadata={
                        "filename": row["filename"],
                        "page": row["page_number"],
                        "chunk": row["chunk_index"],
                    },
                )
            )

        return docs