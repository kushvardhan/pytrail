from fastapi import FastAPI      
from pydantic import BaseModel

app = FastAPI()                   

class Custom(BaseModel):
    name: str
    age: int


@app.get('/ping')
async def ping():
    return {"message": "Ping Checkkk"}

@app.get('/')
async def home():
    return {"message": "Welcome"}

@app.get("/blogs/{blog_id}")
async def get_blog(blog_id: int, req_body: Custom):
    print(req_body)
    return {
        "blog_id": blog_id,
        "req_body": req_body,
        "message": "Blog id PAGE",
        "status": "200 Success"
    }   