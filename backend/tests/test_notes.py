import sqlite3
import pytest

from pathlib import Path
from contextlib import closing
from fastapi.testclient import TestClient
from database import connection
from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test.db"

    monkeypatch.setattr(connection, "DB_PATH", test_db)

    schema_path = (
        Path(connection.__file__).parent / "schema.sql"
    )

    with closing(sqlite3.connect(test_db)) as conn:
        conn.executescript(schema_path.read_text())

        conn.execute(
            "INSERT INTO categories (name) VALUES (?)",
            ("Test Category",)
        )

        conn.commit()

    with TestClient(app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_categories(client):
    response = client.get("/categories")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_note_crud(client):
    category_id = client.get("/categories").json()[0]["id"]

    # CREATE
    response = client.post("/notes", json={
        "title": "Test Note",
        "content": "Testing CRUD",
        "category_id": category_id
    })

    assert response.status_code == 201

    # READ
    notes = client.get("/notes").json()
    assert len(notes) == 1
    note_id = notes[0]["id"]
    assert notes[0]["title"] == "Test Note"

    # UPDATE
    response = client.put(f"/notes/{note_id}", json={
        "title": "Updated Note",
        "content": "Update successful",
        "category_id": category_id
    })

    assert response.status_code == 200
    assert client.get("/notes").json()[0]["title"] == "Updated Note"

    # DELETE
    response = client.delete(f"/notes/{note_id}")

    assert response.status_code == 200
    assert client.get("/notes").json() == []


def test_invalid_note(client):
    response = client.post("/notes", json={
        "title": "",
        "content": "Invalid note",
        "category_id": -1
    })

    assert response.status_code == 422