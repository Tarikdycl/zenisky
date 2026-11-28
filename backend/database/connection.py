import sqlite3
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path(__file__).resolve().parent / "zenisky-dev.db"

def get_connection():
	conn = sqlite3.connect(DB_PATH)

	conn.row_factory = sqlite3.Row
	conn.execute("PRAGMA foreign_keys = ON;")
	
	return conn

@contextmanager
def database_session():
	conn = get_connection()

	try:
		yield conn
		conn.commit()
	except Exception:
		conn.rollback()
		raise

	finally:
		conn.close()

