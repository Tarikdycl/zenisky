import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel, Field


from database.queries import (
	get_categories,
	get_notes,
	add_note,
	update_note,
	delete_note
)


app = FastAPI(title="Zenisky API")

class NoteInput(BaseModel):
	title: str = Field(min_length=1)
	content: str = Field(min_length=1)
	category_id: int = Field(gt=0)

@app.get("/health")

def health_check():
	return {"status":"online"}


@app.get("/categories")
def read_categories():
	return [dict(row) for row in get_categories()]


@app.get("/notes")
def read_notes():
	return [dict(row) for row in get_notes()]


@app.post("/notes", status_code = 201)
def create_note(note: NoteInput):
	try:
	    add_note(
		note.title,
		note.content,
		note.category_id
		)
	except sqlite3.IntegrityError:
		raise HTTPException(
		status_code=409,
		detail="Invalid category or database constraint"
	)

	return {"message": "Note created successfully"}
@app.put("/notes/{note_id}")
def edit_note(note_id: int, note: NoteInput):
	try:
		affected = update_note(
		note_id,
		note.title,
		note.content,
		note.category)

	except sqlite3.IntegrityError:
		raise HTTPException(
		status_code = 409,
		detail="Invalid category or database constraint")

	if affected ==0:
		raise HTTPException(
		status_code=404,
		detail="Note not found")

	return {"message": "Note updated successfully"}

@app.delete("/notes/{note_id}")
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
