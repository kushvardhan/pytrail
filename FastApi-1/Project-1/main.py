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