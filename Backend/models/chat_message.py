import uuid
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy import DateTime
from datetime import datetime
from database import Base
class ChatMessage(Base):
    __tablename__ = "chat_messages"
    id: Mapped[str] = mapped_column( String,primary_key=True,default=lambda:str(uuid.uuid4()))
    session_id: Mapped[str] = mapped_column( ForeignKey( "chat_sessions.id" ) )
    role: Mapped[str] = mapped_column( String )
    message: Mapped[str] = mapped_column( Text)
    created_at = mapped_column(
        DateTime,
        default=datetime.utcnow
    )