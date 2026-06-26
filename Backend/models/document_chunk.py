import uuid
from sqlalchemy import String, Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class DocumentChunk(Base):

    __tablename__ = "document_chunks"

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

    page_number: Mapped[int] = mapped_column(
        Integer
    )

    chunk_index: Mapped[int] = mapped_column(
        Integer
    )

    chunk_text: Mapped[str] = mapped_column(
        Text
    )