from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Pydantic Model: Jo data user se aayega ya wapas jayega
class Todo(BaseModel):
    id: int
    task: str
    completed: bool = False

# Temporary Database (List ki surat mein)
todo_db = []

# -----------------------------------------
@app.post("/todos/", response_model=Todo)
def create_todo(todo: Todo):
    todo_db.append(todo)
    return todo

# ----------------------------------------------
@app.get("/todos/", response_model=List[Todo])
def get_todos():
    return todo_db

# ------------------------------------------
@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todo_db):
        if todo.id == todo_id:
            todo_db[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo nahi mila!")

# ----------------------------------------------------

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todo_db):
        if todo.id == todo_id:
            del todo_db[index]
            return {"message": "Todo delete ho gaya"}
    raise HTTPException(status_code=404, detail="Todo nahi mila!")