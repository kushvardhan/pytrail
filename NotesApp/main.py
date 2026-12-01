from typing import List, Optional
from fastapi import Depends, FastAPI, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session
from database import SessionLocal, check_db_connection, engine
from models import NotesModel

app = FastAPI()


@app.on_event("startup")
def on_startup():
    print("[APP] Starting Notes FastAPI server...")
    check_db_connection()
    try:
        NotesModel.metadata.create_all(bind=engine)
        print("[DB] Tables verified/created.")
    except Exception as e:
        print(f"[DB ERROR] Could not create tables: {e}")


class NotesBase(BaseModel):
    title: str
    content: Optional[str] = None
    isCompleted: bool = False


class NotesCreate(NotesBase):
    pass


class NotesUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    isCompleted: Optional[bool] = None


class NotesResponse(NotesBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        print(f"[DB ERROR] Session error: {e}")
        raise
    finally:
        db.close()


@app.get("/ping")
async def ping_check():
    return {"message": "Ping check for Notes App"}


@app.post("/notes", response_model=NotesResponse, status_code=status.HTTP_201_CREATED)
async def create_note(note: NotesCreate, db: Session = Depends(get_db)):
    db_note = NotesModel(**note.model_dump())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


@app.get("/notes", response_model=List[NotesResponse])
async def get_notes(db: Session = Depends(get_db)):
    return db.query(NotesModel).all()


@app.get("/notes/{id}", response_model=NotesResponse)
async def get_note_by_id(id: int, db: Session = Depends(get_db)):
    note = db.query(NotesModel).filter(NotesModel.id == id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.put("/notes/{id}", response_model=NotesResponse)
async def update_note(id: int, note_update: NotesUpdate, db: Session = Depends(get_db)):
    note = db.query(NotesModel).filter(NotesModel.id == id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    update_data = note_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(note, key, value)
    db.commit()
    db.refresh(note)
    return note


@app.delete("/notes/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(id: int, db: Session = Depends(get_db)):
    note = db.query(NotesModel).filter(NotesModel.id == id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)