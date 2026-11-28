from .connection import get_connection
from .connection import database_session

def get_categories():
	with database_session() as conn:
		return conn.execute("SELECT * FROM categories").fetchall()



def add_note(title, content, category_id):
	with database_session() as conn:

		cursor = conn.execute("""
	INSERT INTO notes(title,content, category_id)
	VALUES (?,?,?)
	""", (title, content, category_id))

		return cursor.lastrowid


def get_notes():
	with database_session() as conn:

		return conn.execute(
	"""
	SELECT notes.id, notes.title, notes.content,
		categories.name AS category,
		notes.created_at, notes.updated_at
	FROM notes
	JOIN categories
	ON notes.category_id = categories.id
	ORDER BY notes.created_at DESC, notes.id DESC
	"""
	).fetchall()


def update_note(note_id, title, content, category_id):
	with database_session() as conn:

		cursor = conn.execute(
	"""
	UPDATE notes
	SET title= ?,
		content = ?,
		category_id = ?,
		updated_at = CURRENT_TIMESTAMP
	WHERE id = ?
	""",
	 (title, content, category_id, note_id))
	
		return cursor.rowcount


def delete_note(note_id):
	with database_session() as conn:

		cursor = conn.execute(
	"DELETE FROM notes WHERE id = ?",
	(note_id,)
	)
	
		return cursor.rowcount
