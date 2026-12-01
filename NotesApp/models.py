from sqlalchemy import Column, Integer, String
from database import Base

class NotesModel(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True, index=True)
    title= Column(String, index=True)
    content=Column(String, index=True, nullable=True)
    isCompleted = Column(Boolean, default=False)