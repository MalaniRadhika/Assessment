import uuid 
from sqlalchemy import String , ForeignKey 
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped , mapped_column 
from database import Base 
class Document(Base):
    __tablename__="documents"
    id:Mapped[str] = mapped_column(String , primary_key=True , default=lambda:str(uuid.uuid4()))
    corpus_id: Mapped[str] = mapped_column(
    ForeignKey("corpus.id", ondelete="CASCADE"),
    nullable=False)
    filename: Mapped[str] = mapped_column(String)
    file_url: Mapped[str] = mapped_column(String )
    corpus = relationship("Corpus")