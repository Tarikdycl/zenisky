
# Zenisky

**Local-first personal intelligence powered by Edge AI.**

Zenisky is a self-hosted knowledge management and productivity system running on a Raspberry Pi 5. It transforms unstructured notes into organized, actionable information using a locally deployed language model without relying on cloud-based inference.

## Features

- AI-powered note classification and title generation
- Structured summaries, tags, and suggested tasks via API
- Local LLM inference using Qwen 2.5 (1.5B)
- Rule-based fallback when LLM inference fails
- REST API with Pydantic validation
- Web interface for note capture, browsing, and search
- Relational SQLite database
- Task creation and urgent task retrieval
- API key authentication and security logging
- Automated API and security tests

## Architecture

```mermaid
flowchart LR
    A[Web Interface] --> B[FastAPI]
    B --> C[Local LLM - Ollama]
    C --> D[Output Validation]
    D --> E[(SQLite)]
    B --> F[Rule-Based Fallback]
    F --> E
```

## Technology Stack

| Layer | Technology |
|---|---|
| Hardware | Raspberry Pi 5 — 8 GB |
| OS | Raspberry Pi OS |
| Language | Python |
| Backend | FastAPI |
| Database | SQLite |
| AI Runtime | Ollama |
| Model | Qwen 2.5 — 1.5B |
| Frontend | HTML, CSS, JavaScript |
| Testing | Pytest |

## AI Pipeline

The intelligence engine classifies incoming notes, generates concise titles and summaries, and suggests actionable tasks.

Model responses are validated against a structured schema before note persistence. A deterministic fallback ensures note capture remains available when the model is unavailable.

All inference runs locally on the Raspberry Pi CPU.

## Run Locally

With the database initialized and Ollama running:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

ollama pull qwen2.5:1.5b

export ZENISKY_API_KEY="$(openssl rand -hex 32)"
export ZENISKY_LLM_ENABLED=1

cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open `http://localhost:8000` or use SSH port forwarding.

## Testing

```bash
cd backend
python -m pytest -v
```

## Roadmap

- [x] Relational database and REST API
- [x] Web interface and intelligent note capture
- [x] API authentication
- [x] Local LLM integration
- [x] Structured output validation and fallback
- [ ] LLM evaluation and performance benchmarking
- [ ] Persistent AI-generated metadata
- [ ] Semantic search and embeddings
- [ ] Encrypted storage

## Project Status

Working MVP under active development.

## Author

**Tarik Duran Yucel**

Data Science · Machine Learning · AI Systems Engineering

---

*Your mind. Your hardware. Your data.*