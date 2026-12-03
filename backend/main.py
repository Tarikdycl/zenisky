from fastapi import FastAPI, Depends
from security import verify_api_key
from database.queries import get_categories
from api.notes import router as notes_router

from pathlib import Path
from fastapi.staticfiles import StaticFiles

from api.tasks import router as tasks_router


app = FastAPI(
    title="Zenisky API",
    version="0.1.0",
    dependencies=[Depends(verify_api_key)]
)

app.include_router(notes_router)
app.include_router(tasks_router)


@app.get("/health")
def health_check():
    return {"status": "online"}


@app.get("/categories")
def read_categories():
    return [dict(row) for row in get_categories()]

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app.mount(
    "/",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend"
)