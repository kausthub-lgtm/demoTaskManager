from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(title="Task Manager API", version="1.0.0")

# In-memory database
tasks_db = []
task_id_counter = 1


class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False


@app.get("/")
async def root():
    return {"message": "Welcome to Task Manager API"}


@app.get("/tasks")
async def get_tasks():
    """Get all tasks"""
    return {"tasks": tasks_db}


@app.post("/tasks")
async def create_task(task: Task):
    """Create a new task"""
    global task_id_counter
    # TODO: Implement task creation logic
    pass


@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    """Get a specific task by ID"""
    # TODO: Implement task retrieval
    pass


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)