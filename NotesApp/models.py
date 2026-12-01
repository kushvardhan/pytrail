from sqlalchemy import Boolean, Column, Integer, String
from database import Base


class NotesModel(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True)
    content = Column(String(500), index=True, nullable=True)
    isCompleted = Column(Boolean, default=False)