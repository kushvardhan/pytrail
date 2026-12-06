from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()
todos = []

class Todo(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

@app.get('/ping')
async def ping():
    return {"message": "PING CHECK from TODO fastapi app"}

@app.get('/todos')
async def getTodos():
    return {"Todos": todos}

@app.get('/todos/{id}')
async def getTodoById(id: int):
    for i in range(len(todos)):
        if todos[i]['id'] == id:
            return {"id": id, "todo": todos[i], "todos": todos}
    return {"error": "Todo not found", "todos": todos}

@app.post('/todos')
async def createTodo(todo: Todo):
    todos.append(todo.model_dump())
    return {"id": todo.id, "message": "Todo created successfully", "todos": todos}

@app.delete('/todos/{id}')
async def deleteTodo(id: int):
    for i in range(len(todos)):
        if todos[i]['id'] == id:
            todos.pop(i)
            return {"id": id, "message": "Todo deleted successfully", "todos": todos}
    return {"error": "Todo not found", "todos": todos}

@app.put('/todos/{id}')
async def updateTodo(id: int, todo: Todo):
    for i in range(len(todos)):
        if todos[i]['id'] == id:
            todos[i] = todo.model_dump()
            return {"id": id, "message": "Todo updated successfully", "todos": todos}
    return {"error": "Todo not found", "todos": todos}   