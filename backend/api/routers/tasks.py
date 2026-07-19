from fastapi import APIRouter
from typing import List

router = APIRouter()

# Dummy task data
TASKS = [
    {"id": 1, "title": "Buy groceries", "status": "pending"},
    {"id": 2, "title": "Write documentation", "status": "completed"}
]

@router.get("/")
def get_tasks():
    return TASKS

@router.post("/")
def create_task(title: str):
    new_task = {"id": len(TASKS) + 1, "title": title, "status": "pending"}
    TASKS.append(new_task)
    return new_task
