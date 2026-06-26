import uuid

from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from pgvector.sqlalchemy import Vector

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from database import Base


class DocumentEmbedding(Base):

    __tablename__ = "document_embeddings"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    corpus_id: Mapped[str] = mapped_column(
        ForeignKey("corpus.id")
    )

    document_id: Mapped[str] = mapped_column(
        ForeignKey("documents.id")
    )

    chunk_id: Mapped[str] = mapped_column(
        ForeignKey("document_chunks.id")
    )

    filename: Mapped[str] = mapped_column(
        String
    )

    page_number: Mapped[int] = mapped_column(
        Integer
    )

    chunk_index: Mapped[int] = mapped_column(
        Integer
    )

    content: Mapped[str] = mapped_column(
        Text
    )

    embedding = mapped_column(
        Vector(384)
    )