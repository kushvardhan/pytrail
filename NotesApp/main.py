from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app=FastAPI()

class NotesBase(BaseModel):
    id: int
    title: str
    content: Optional[str] = None
    isCompleted: bool = False


@app.get("/ping")
async def pingCheck():
    return {"message": "Ping check for Notes App"}


    