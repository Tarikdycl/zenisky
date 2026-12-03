import sqlite3

from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, AwareDatetime

from database.queries import get_urgent_tasks, add_task


class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    category_id: int = Field(gt=0)
    description: str | None = None
    priority: int = Field(default=2, ge=1, le=3)
    due_at: AwareDatetime | None = None
    note_id: int | None = Field(default=None, gt=0)
router = APIRouter(
    prefix = "/tasks",
    tags = ["Tasks"]
)


@router.get("/urgent")

def read_urgent_tasks():
    return [dict(row) for row in get_urgent_tasks()]


@router.post("", status_code=201)
def create_task(task: TaskInput):

    due_at = (
        task.due_at.astimezone(timezone.utc).isoformat()
        if task.due_at else None
    )

    try:
        task_id = add_task(
            title=task.title,
            category_id=task.category_id,
            description=task.description,
            priority=task.priority,
            due_at=due_at,
            note_id=task.note_id
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Invalid database constraint"
        )

    return {
        "id": task_id,
        "message": "Task created successfully"
    }