import sqlite3

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from classifier import classify_note, generate_title
from database.queries import get_categories


from database.queries import (
    get_notes,
    add_note,
    update_note,
    delete_note
)

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


class NoteInput(BaseModel):
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)
    category_id: int = Field(gt=0)


class CaptureInput(BaseModel):
    content: str = Field(min_length=1, max_length=4000)


@router.get("")
def read_notes():
        return [dict(row) for row in get_notes()]

@router.post("", status_code = 201)
def create_note(note: NoteInput):
        try:
            note_id = add_note(
                note.title,
                note.content,
                note.category_id
                        )
        except sqlite3.IntegrityError:
                raise HTTPException(
                status_code=409,
                detail="Invalid category or database constraint"
        )

        return {"id": note_id
                ,"message": "Note created successfully"}

@router.put("/{note_id}")
def edit_note(note_id: int, note: NoteInput):
        try:
                affected = update_note(
                note_id,
                note.title,
                note.content,
                note.category_id)

        except sqlite3.IntegrityError:
                raise HTTPException(
                status_code = 409,
                detail="Invalid category or database constraint")

        if affected ==0:
                raise HTTPException(
                status_code=404,
                detail="Note not found")

        return {"message": "Note updated successfully"}

@router.delete("/{note_id}")
def remove_note(note_id: int):

        try:
                affected = delete_note(note_id)

        except sqlite3.IntegrityError:
                raise HTTPException(
                        status_code=409,
                        detail="Note has linked records"
                )
        if affected == 0:
                raise HTTPException(
                        status_code=404,
                        detail = "Note not found"
                        )

        return{"message": "Note deleted successfully"}

@router.post("/capture", status_code=201)
def capture_note(note: CaptureInput):

    content = note.content.strip()

    if not content:
        raise HTTPException(
            status_code=422,
            detail="Note cannot be empty"
        )

    category = classify_note(content)
    title = generate_title(content)

    categories = {
        row["name"]: row["id"]
        for row in get_categories()
    }

    if category not in categories:
        category = "Inbox"

    category_id = categories.get(category)

    if category_id is None:
        raise HTTPException(
            status_code=503,
            detail="Inbox category not configured"
        )

    note_id = add_note(title, content, category_id)

    return {
        "id": note_id,
        "title": title,
        "category": category
    }

