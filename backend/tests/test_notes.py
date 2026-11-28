import sqlite3
import pytest

from pathlib import Path
from contextlib import closing
from fastapi.testclient import TestClient

from database import connection
from main import app
from sentinel import HONEYTOKEN


# TEST ENVIRONMENT

@pytest.fixture
def client(tmp_path, monkeypatch):

    monkeypatch.setenv(
        "ZENISKY_API_KEY",
        "test-secret-key"
    )

    test_db = tmp_path / "test.db"

    monkeypatch.setattr(connection, "DB_PATH", test_db)

    schema_path = (
        Path(connection.__file__).parent / "schema.sql"
    )

    with closing(sqlite3.connect(test_db)) as conn:

        conn.executescript(schema_path.read_text())

        conn.executemany(
            "INSERT INTO categories (name) VALUES (?)",
            [
                ("Test Category",),
                ("Academics",),
                ("Inbox",)
            ]
        )

        conn.commit()

    with TestClient(app) as test_client:

        test_client.headers.update({
            "X-Zenisky-Key": "test-secret-key"
        })

        yield test_client


# SYSTEM TESTS

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_categories(client):
    response = client.get("/categories")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# CRUD TESTS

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
    assert notes[0]["title"] == "Test Note"

    note_id = notes[0]["id"]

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


# SECURITY TESTS

def test_missing_api_key(client):

    del client.headers["X-Zenisky-Key"]

    response = client.get("/notes")

    assert response.status_code == 401


def test_invalid_api_key(client):

    response = client.get(
        "/notes",
        headers={"X-Zenisky-Key": "wrong-key"}
    )

    assert response.status_code == 401


def test_valid_api_key(client):

    response = client.get("/notes")

    assert response.status_code == 200


# SENTINEL TESTS

def test_honeytoken(client, caplog):

    response = client.get(
        "/notes",
        headers={"X-Zenisky-Key": HONEYTOKEN}
    )

    assert response.status_code == 401
    assert "HONEYTOKEN_TRIGGERED" in caplog.text


# AUTOMATIC CLASSIFICATION TESTS

def test_capture_note(client):

    response = client.post("/notes/capture", json={
        "content": "MTSU discrete exam tomorrow"
    })

    assert response.status_code == 201
    assert response.json()["category"] == "Academics"

    notes = client.get("/notes").json()

    assert len(notes) == 1
    assert notes[0]["category"] == "Academics"
    assert notes[0]["content"] == "MTSU discrete exam tomorrow"


def test_capture_unknown(client):

    response = client.post("/notes/capture", json={
        "content": "Hello world"
    })

    assert response.status_code == 201
    assert response.json()["category"] == "Inbox"


def test_capture_empty(client):

    response = client.post("/notes/capture", json={
        "content": "   "
    })

    assert response.status_code == 422