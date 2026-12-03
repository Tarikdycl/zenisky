from ollama import Client
from pydantic import BaseModel, Field

Model = "qwen2.5:1.5b"

client = Client(
    host = "http://127.0.0.1:11434",
    timeout=45
)

class NoteAnalysis(BaseModel):
    title: str = Field(min_length=1, max_length =65)
    category: str
    summary: str
    tags: list[str]
    suggested_tasks: list[str]