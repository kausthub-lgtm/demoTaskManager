from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={404: {"description": "Task not found"}}
)

# In-memory database
tasks_db = []
task_id_counter = 1


class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False


@router.get("/")
async def get_tasks():
    """Get all tasks"""
    return {"tasks": tasks_db}


@router.post("/")
async def create_task(task: Task):
    """Create a new task"""
    global task_id_counter
    task.id = task_id_counter
    tasks_db.append(task)
    task_id_counter += 1
    return task


@router.get("/{task_id}")
async def get_task(task_id: int):
    """Get a specific task by ID"""
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")


@router.put("/{task_id}")
async def update_task(task_id: int, updated_task: Task):
    """Update a specific task by ID"""
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            updated_task.id = task_id  # Ensure ID remains the same
            tasks_db[i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")


@router.delete("/{task_id}")
async def delete_task(task_id: int):
    """Delete a specific task by ID"""
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            deleted_task = tasks_db.pop(i)
            return {"message": f"Task with id {task_id} deleted successfully"}
    raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
