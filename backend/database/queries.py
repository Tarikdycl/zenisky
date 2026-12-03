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


def get_urgent_tasks():
    with database_session() as conn:
        return conn.execute("""
            SELECT
                tasks.id,
                tasks.title,
                tasks.priority,
                tasks.due_at,
                tasks.status,
                categories.name AS category
            FROM tasks
            JOIN categories
                ON tasks.category_id = categories.id
            WHERE status IN ('pending', 'in_progress')
            AND (
                priority = 3
                OR datetime(due_at) <= datetime('now', '+1 day')
            )
            ORDER BY priority DESC, due_at ASC
        """).fetchall()

def add_task(title, category_id, description=None,
             priority=2, due_at=None, note_id=None):

    with database_session() as conn:
        cursor = conn.execute("""
            INSERT INTO tasks (
                title,
                category_id,
                description,
                priority,
                due_at,
                note_id
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title,
            category_id,
            description,
            priority,
            due_at,
            note_id
        ))

        return cursor.lastrowid