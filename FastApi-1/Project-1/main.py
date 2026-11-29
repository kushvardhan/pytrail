from fastapi import FastAPI

app = FastAPI()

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

@app.get("/blogs/{blog_id}")
async def read_blog(blog_id:int, q: str=None, name: str=''):
    print(q,name);
    return {
        "blog_id": blog_id,
        "response": 200
    }

