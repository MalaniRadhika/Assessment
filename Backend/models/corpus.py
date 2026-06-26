import uuid
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from database import Base

class Corpus(Base):
    __tablename__ = "corpus"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    name: Mapped[str] = mapped_column(
        String,
        nullable=False
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey(
            "users.id"      # FIX HERE
            ), nullable=False )
    user = relationship( "User", back_populates="corpus")
    documents = relationship("Document" ,cascade="all, delete-orphan")