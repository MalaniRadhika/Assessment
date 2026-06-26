import uuid 
from datetime import datetime 
from sqlalchemy import String
from sqlalchemy import DateTime 

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship 

from database import Base


class User(Base):
    __tablename__ = "users"
    id :Mapped[str] = mapped_column(String , primary_key=True, default=lambda:str(uuid.uuid4()))
    username: Mapped[str] = mapped_column(String(100),unique=True, nullable=False)
    password_hash : Mapped[str] = mapped_column(String , nullable=False)
    created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
    corpus=relationship("Corpus",back_populates="user")