from datetime import datetime
from sqlalchemy import String, DateTime, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
from sqlalchemy import ForeignKey,Integer
from pgvector.sqlalchemy import Vector
class Document(Base):
    __tablename__="documents"
    id: Mapped[int] = mapped_column(primary_key=True)
    filename:Mapped[str]=mapped_column(String(255))
    uploded_at:Mapped[datetime]=mapped_column(
        DateTime,
        default=datetime.utcnow
    )
    
    chunks:Mapped[list["Chunk"]]=relationship(
        back_populates="document",
        cascade="all,delete-orphan"
    )
class Chunk(Base):
    __tablename__="chunks"
    id:Mapped[int]=mapped_column(primary_key=True)
    document_id:Mapped[int]=mapped_column(
        ForeignKey("documents.id")
        )
    chunk_number:Mapped[int]=mapped_column(Integer)
    chunk_text:Mapped[str]=mapped_column(Text)
    embedding:Mapped[list[float]]=mapped_column(Vector(384))
    document:Mapped["Document"]=relationship(
        back_populates="chunks"
    )
class ConversationHistory(Base):
    __tablename__="conversation_history"
    id:Mapped[int]=mapped_column(primary_key=True)
    
    session_id:Mapped[str]=mapped_column(
        String(100),
        index=True
    )  
    
    user_question:Mapped[str]=mapped_column(Text)
    assistant_answer:Mapped[str]=mapped_column(Text)
    
    created_at:Mapped[datetime]=mapped_column(
        DateTime,
        default=datetime.utcnow
    )     
    
    