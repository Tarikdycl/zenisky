from fastapi import FastAPI
from database.queries import get_categories
from api.notes import router as notes_router

app = FastAPI(title="Zenisky API")

app.include_router(notes_router)


@app.get("/health")
def health_check():
    return {"status": "online"}


@app.get("/categories")
def read_categories():
    return [dict(row) for row in get_categories()]

@app.get("/health")

def health_check():
        return {"status":"online"}


@app.get("/categories")
def read_categories():
        return [dict(row) for row in get_categories()]
