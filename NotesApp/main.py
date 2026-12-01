from fastapi import FastAPI
from pydantic import BaseModel
from models import NotesModel
from typing import Optional

app=FastAPI()

TodoModel.metadata.create_all(bind=engine)

class NotesBase(BaseModel):
    title: str
    content: Optional[str] = None
    isCompleted: bool = False


class TodoCreate(TodoBase):
    pass

class TodoUpdate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id:int


@app.get("/ping")
async def pingCheck():
    return {"message": "Ping check for Notes App"}


    