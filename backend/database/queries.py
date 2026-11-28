from .connection import get_connection


def get_categories():
	conn = get_connection()
	
	rows = conn.execute(
	"SELECT * FROM categories"
	).fetchall()

	conn.close()

	return rows



def add_note(title, content, category_id):
	conn = get_connection()

	conn.execute("""
	INSERT INTO notes(title,content, category_id)
	VALUES (?,?,?)
	""", (title, content, category_id))

	conn.commit()
	conn.close()



def get_notes():
	conn = get_connection()

	rows = conn.execute(
	"""
	SELECT notes.id, notes.title, notes.content,
		categories.name AS category,
		notes.created_at
	FROM notes
	JOIN categories
	ON notes.category_id = categories.id
	ORDER BY notes.created_at DESC, notes.id DESC
	"""
	).fetchall()

	conn.close()

	return rows


def update_note(note_id, title, content, category_id):
	conn = get_connection()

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
	
	conn.commit()
	conn.close()

	return cursor.rowcount


def delete_note(note_id):
	conn = get_connection()

	cursor = conn.execute(
	"DELETE FROM notes WHERE id = ?",
	(note_id,)
	)
	conn.commit()
	conn.close()

	return cursor.rowcount
