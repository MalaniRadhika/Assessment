import uuid
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from database import Base
class ChatSession(Base):
    __tablename__ = "chat_sessions"
    id: Mapped[str] = mapped_column( String,primary_key=True, default=lambda:str(uuid.uuid4()) )
    corpus_id: Mapped[str] = mapped_column( ForeignKey( "corpus.id"))
    user_id: Mapped[str] = mapped_column( ForeignKey( "users.id" ))