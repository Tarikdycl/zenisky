# Zenisky

### A Privacy-First Personal Intelligence System

Zenisky is a self-hosted personal knowledge and productivity system designed to run on a Raspberry Pi. It connects notes, projects, tasks, people, events, and professional relationships within a unified relational database.

## Core Principles

- Privacy by design
- Local-first data storage
- Self-hosted infrastructure
- Relational knowledge organization
- Local AI integration
- Full ownership of personal data

## Technology Stack

| Layer | Technology | Status |
|---|---|---|
| Hardware | Raspberry Pi 5 — 8 GB | Ready |
| Operating System | Raspberry Pi OS | Ready |
| Database | SQLite | In development |
| Backend | Python, FastAPI | Planned |
| Frontend | Web interface | Planned |
| Web Server | Nginx | Installed |
| AI/ML | Local NLP and embeddings | Planned |
| Version Control | Git & GitHub | Ready |
| Security | Encryption and private networking | Planned |

## Database Architecture

Zenisky's initial architecture consists of 18 interconnected tables.

| Module | Tables |
|---|---|
| Knowledge | categories, notes, tags, note_tags |
| People | people, organizations, person_affiliations |
| Observations | observations |
| Events | events, event_people |
| Personal Profiles | astrology, numerology, numerology_years |
| Networking | network_contacts |
| Productivity | projects, tasks |
| Relationships | note_people, note_events |

## Project Roadmap

- [x] Raspberry Pi environment setup
- [x] SSH configuration
- [x] Nginx installation
- [x] Private GitHub repository
- [x] Initial SQLite schema
- [ ] Database migrations and validation
- [ ] Python database integration
- [ ] CRUD operations
- [ ] Encrypted storage
- [ ] Authentication and authorization
- [ ] FastAPI backend
- [ ] Mobile-friendly interface
- [ ] Automatic note classification
- [ ] Semantic search
- [ ] Local AI assistant
- [ ] System monitoring

## Privacy and Security

Personal databases, credentials, private notes, and backups must never be committed to GitHub.

The current development environment uses synthetic test data. Encryption and authentication must be implemented before storing sensitive personal information.

## Project Status

Early development — database foundation.

## Author

Tarik Duran Yucel

Data Science | Machine Learning | Software Engineering
