from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Custom(BaseModel):
    name: str
    age: int

@app.get("/ping")
async def root():
    return {
        "message":"Hello World"
    }

@app.get('/')
async def root():
    return {
        "messsage": "Welcome"
    }

@app.get("/blogs/comments")
async def read_blog_comments():
    return {
        "message": "Blog Comment"
    }

@app.post("/blogs/{blog_id}")
async def read_blog(blog_id:int, request_body: Custom ,q: str=None, name: str=''):
    print(q,name);
    return {
        "blog_id": blog_id,
        "response": 200,
        "request_body": request_body
    }

