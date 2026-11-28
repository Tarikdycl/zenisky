# Zenisky

### A # Zenisky

### Privacy-First Personal Intelligence System

Zenisky is a self-hosted personal intelligence, knowledge management,
and productivity system designed to run on a Raspberry Pi.

It connects personal notes, people, events, projects, academic work,
professional relationships, and daily responsibilities through a
unified relational database.

## Core Principles

- Privacy by design
- Local-first architecture
- Self-hosted infrastructure
- Relational knowledge organization
- Data ownership
- Local AI integration
- Modular and scalable development

## Technology Stack

| Layer | Technology | Status |
|---|---|---|
| Hardware | Raspberry Pi 5 — 8 GB | Ready |
| Operating System | Raspberry Pi OS 64-bit | Ready |
| Database | SQLite | Implemented |
| Database Access | Python sqlite3 | Implemented |
| Backend API | FastAPI | Implemented |
| Frontend | Responsive web interface | Planned |
| Web Server | Nginx | Installed |
| AI/ML | Local NLP and embeddings | Planned |
| Version Control | Git & GitHub | Ready |
| Security | Encryption and private networking | Planned |

## System Architecture

```mermaid
flowchart TD
    A[Mobile / Desktop] --> B[Web Interface]
    B --> C[FastAPI]
    C --> D[Service Layer]
    D --> E[Database Access Layer]
    D --> F[Local AI Engine]
    E --> G[(SQLite Database)]
    F --> D
```

The database access layer is currently implemented.
The API, frontend, and local AI layers are planned.

## Project Structure

```text
zenisky/
├── backend/
│   └── database/
│       ├── connection.py
│       ├── queries.py
│       ├── schema.sql
│       ├── migrations/
│       │   └── 001_link_projects.sql
│       └── zenisky-dev.db
├── .gitignore
└── README.md
```

Database files are excluded from version control.

## Database Architecture

Zenisky's database architecture consists of 18 interconnected tables.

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

## Entity Relationship Diagram

```mermaid
erDiagram
    CATEGORIES ||--o{ NOTES : classifies
    CATEGORIES o|--o{ PROJECTS : classifies
    CATEGORIES ||--o{ TASKS : classifies

    PROJECTS o|--o{ NOTES : contains
    PROJECTS o|--o{ TASKS : contains
    NOTES o|--o{ TASKS : generates

    NOTES ||--o{ OBSERVATIONS : contains
    PEOPLE o|--o{ OBSERVATIONS : concerns
    EVENTS o|--o{ OBSERVATIONS : contextualizes

    PEOPLE ||--o{ PERSON_AFFILIATIONS : holds
    ORGANIZATIONS o|--o{ PERSON_AFFILIATIONS : hosts

    PEOPLE ||--o| ASTROLOGY : has
    PEOPLE ||--o| NUMEROLOGY : has
    PEOPLE ||--o{ NUMEROLOGY_YEARS : tracks
    PEOPLE ||--o| NETWORK_CONTACTS : has

    PEOPLE ||--o{ EVENT_PEOPLE : participates
    EVENTS ||--o{ EVENT_PEOPLE : includes

    NOTES ||--o{ NOTE_PEOPLE : references
    PEOPLE ||--o{ NOTE_PEOPLE : linked_to

    NOTES ||--o{ NOTE_EVENTS : references
    EVENTS ||--o{ NOTE_EVENTS : linked_to

    NOTES ||--o{ NOTE_TAGS : contains
    TAGS ||--o{ NOTE_TAGS : labels
```

## Knowledge Management

Zenisky organizes information into the following categories:

- Psychology
- AI & Machine Learning
- Projects
- Journal
- People
- Observations
- Events
- Thoughts
- Academics
- Life Admin
- Networking
- Business
- Career
- Finance
- Ideas
- Goals
- Inbox

Notes can be connected to projects, people, events, and tags.

## People and Relationship Management

The People module maintains a central identity for each person.

It supports:

- Personal observations
- Event participation
- Professional relationships
- Educational backgrounds
- Occupations and employment
- Organizational affiliations
- Optional astrology profiles
- Optional numerology profiles
- Year-specific numerology records

Astrology and numerology are stored as optional belief-based
information, separate from factual observations and scientific
psychological assessments.

## Productivity Management

The productivity module organizes:

- Personal projects
- University assignments
- LeetCode practice
- AI/ML research
- Career development
- Insurance and vehicle maintenance
- Housing and appointments
- Personal schedules
- Daily responsibilities

Tasks support priorities, deadlines, completion timestamps,
status tracking, categories, and optional project associations.

## Database Access Layer

Python communicates with SQLite through a dedicated database
access layer.

```mermaid
flowchart TD
    A[Python Application] --> B[queries.py]
    B --> C[connection.py]
    C --> D[sqlite3 Engine]
    D --> E[(zenisky-dev.db)]
```

### Database Connection

The connection module establishes SQLite connections, enables
foreign key enforcement, and configures named-column access
through sqlite3.Row.

### Database Operations

| Function | Operation | SQL |
|---|---|---|
| get_connection() | Database connection | PRAGMA |
| get_categories() | Retrieve categories | SELECT |
| add_note() | Create notes | INSERT |
| get_notes() | Retrieve notes | SELECT / JOIN |
| update_note() | Modify notes | UPDATE |
| delete_note() | Remove notes | DELETE |

All write operations use parameterized SQL queries.

Create, Read, and Update have been manually tested.
Delete is implemented and requires final verification.

## Database Initialization

For a new development database:

```bash
cd backend/database

sqlite3 -bail zenisky-dev.db < schema.sql

sqlite3 -bail zenisky-dev.db < migrations/001_link_projects.sql
```

Run each migration only once per database.

Verify the database:

```bash
sqlite3 zenisky-dev.db ".tables"
sqlite3 zenisky-dev.db "PRAGMA foreign_key_check;"
```

Categories can then be populated using SQL INSERT statements.

## Privacy and Security

### Implemented

- Private GitHub repository
- Local SQLite storage
- Parameterized SQL queries
- SQL injection prevention through parameter binding
- Foreign key enforcement
- Database constraints
- Sensitive file exclusion through .gitignore

### Planned

- Encrypted database storage
- Authentication and authorization
- Secure session management
- Private VPN access
- Encrypted backups
- Input validation
- Security testing
- Local AI inference

Sensitive personal information must not be stored until
the required security protections have been implemented.

Personal databases, credentials, private notes, and backups
must never be committed to GitHub.

## AI Integration

The planned AI pipeline will process incoming notes locally.

```mermaid
flowchart TD
    A[Raw User Input] --> B[Local AI Model]
    B --> C[Structured JSON]
    C --> D[Python Validation]
    D --> E[Category Resolution]
    E --> F[Parameterized Queries]
    F --> G[(SQLite Database)]
```

The AI model will not execute SQL directly.

Planned capabilities:

- Automatic note classification
- Entity extraction
- Relationship suggestions
- Task extraction
- Semantic search
- Local question answering
- Personalized knowledge retrieval

## REST API

Zenisky exposes its database operations through FastAPI.

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check API status |
| GET | /categories | Retrieve categories |
| GET | /notes | Retrieve notes |
| POST | /notes | Create a note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |

```mermaid
flowchart TD
    A[Client] --> B[FastAPI]
    B --> C[Pydantic Validation]
    C --> D[CRUD Functions]
    D --> E[SQLite Database]
```

### Run the API

```bash
source .venv/bin/activate
cd backend
uvicorn main:app --host 127.0.0.1 --port 8000
```

Interactive API documentation is available at `/docs`.

The API is currently restricted to localhost.
Authentication, encryption and functional testing are pending.

## Development Roadmap

### Phase 1 — Infrastructure

- [x] Raspberry Pi setup
- [x] SSH configuration
- [x] Nginx installation
- [x] Git configuration
- [x] Private GitHub repository

### Phase 2 — Database Foundation

- [x] SQLite setup
- [x] Relational database design
- [x] Database schema
- [x] Database migration implementation
- [x] Python database connection
- [x] Note CRUD implementation
- [x] Parameterized SQL queries
- [ ] Complete database validation
- [ ] Automated database tests

### Phase 3 — Backend Development

- [x] Python virtual environment
- [x] Dependency management
- [x] FastAPI setup
- [x] REST API endpoints
- [x] Pydantic data validation
- [x] Initial HTTP error handling
- [x] Swagger API documentation
- [ ] API functional testing
- [ ] Automated testing
- [ ] Service layer

### Phase 4 — Security

- [ ] Encrypted storage
- [ ] Authentication
- [ ] Authorization
- [ ] Private networking
- [ ] Encrypted backups
- [ ] Security testing

### Phase 5 — User Interface

- [ ] Desktop dashboard
- [ ] Mobile-friendly interface
- [ ] Quick note capture
- [ ] People management
- [ ] Project and task management
- [ ] System monitoring

### Phase 6 — Artificial Intelligence

- [ ] Local AI model integration
- [ ] Automatic categorization
- [ ] Entity extraction
- [ ] Embeddings
- [ ] Semantic search
- [ ] Personal AI assistant

## Current Status

Database foundation and initial database access layer implemented.

Next milestone: FastAPI backend development.

## Author

**Tarik Duran Yucel**

Data Science | Machine Learning | Software Engineering

---

*Your mind. Your hardware. Your data.*Privacy-First Personal Intelligence System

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
- [ ] 
Tarik Duran Yucel

Data Science | Machine Learning | Software Engineering
# Zenisky

### Privacy-First Personal Intelligence System

Zenisky is a self-hosted personal intelligence, knowledge management,
and productivity system designed to run on a Raspberry Pi.

It connects personal notes, people, events, projects, academic work,
professional relationships, and daily responsibilities through a
unified relational database.

## Core Principles

- Privacy by design
- Local-first architecture
- Self-hosted infrastructure
- Relational knowledge organization
- Data ownership
- Local AI integration
- Modular and scalable development

## Technology Stack

| Layer | Technology | Status |
|---|---|---|
| Hardware | Raspberry Pi 5 — 8 GB | Ready |
| Operating System | Raspberry Pi OS 64-bit | Ready |
| Database | SQLite | Implemented |
| Database Access | Python sqlite3 | Implemented |
| Backend API | FastAPI | Planned |
| Frontend | Responsive web interface | Planned |
| Web Server | Nginx | Installed |
| AI/ML | Local NLP and embeddings | Planned |
| Version Control | Git & GitHub | Ready |
| Security | Encryption and private networking | Planned |

## System Architecture

```mermaid
flowchart TD
    A[Mobile / Desktop] --> B[Web Interface]
    B --> C[FastAPI]
    C --> D[Service Layer]
    D --> E[Database Access Layer]
    D --> F[Local AI Engine]
    E --> G[(SQLite Database)]
    F --> D
```

The database access layer is currently implemented.
The API, frontend, and local AI layers are planned.

## Project Structure

```text
zenisky/
├── backend/
│   └── database/
│       ├── connection.py
│       ├── queries.py
│       ├── schema.sql
│       ├── migrations/
│       │   └── 001_link_projects.sql
│       └── zenisky-dev.db
├── .gitignore
└── README.md
```

Database files are excluded from version control.

## Database Architecture

Zenisky's database architecture consists of 18 interconnected tables.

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

## Entity Relationship Diagram

```mermaid
erDiagram
    CATEGORIES ||--o{ NOTES : classifies
    CATEGORIES o|--o{ PROJECTS : classifies
    CATEGORIES ||--o{ TASKS : classifies

    PROJECTS o|--o{ NOTES : contains
    PROJECTS o|--o{ TASKS : contains
    NOTES o|--o{ TASKS : generates

    NOTES ||--o{ OBSERVATIONS : contains
    PEOPLE o|--o{ OBSERVATIONS : concerns
    EVENTS o|--o{ OBSERVATIONS : contextualizes

    PEOPLE ||--o{ PERSON_AFFILIATIONS : holds
    ORGANIZATIONS o|--o{ PERSON_AFFILIATIONS : hosts

    PEOPLE ||--o| ASTROLOGY : has
    PEOPLE ||--o| NUMEROLOGY : has
    PEOPLE ||--o{ NUMEROLOGY_YEARS : tracks
    PEOPLE ||--o| NETWORK_CONTACTS : has

    PEOPLE ||--o{ EVENT_PEOPLE : participates
    EVENTS ||--o{ EVENT_PEOPLE : includes

    NOTES ||--o{ NOTE_PEOPLE : references
    PEOPLE ||--o{ NOTE_PEOPLE : linked_to

    NOTES ||--o{ NOTE_EVENTS : references
    EVENTS ||--o{ NOTE_EVENTS : linked_to

    NOTES ||--o{ NOTE_TAGS : contains
    TAGS ||--o{ NOTE_TAGS : labels
```

## Knowledge Management

Zenisky organizes information into the following categories:

- Psychology
- AI & Machine Learning
- Projects
- Journal
- People
- Observations
- Events
- Thoughts
- Academics
- Life Admin
- Networking
- Business
- Career
- Finance
- Ideas
- Goals
- Inbox

Notes can be connected to projects, people, events, and tags.

## People and Relationship Management

The People module maintains a central identity for each person.

It supports:

- Personal observations
- Event participation
- Professional relationships
- Educational backgrounds
- Occupations and employment
- Organizational affiliations
- Optional astrology profiles
- Optional numerology profiles
- Year-specific numerology records

Astrology and numerology are stored as optional belief-based
information, separate from factual observations and scientific
psychological assessments.

## Productivity Management

The productivity module organizes:

- Personal projects
- University assignments
- LeetCode practice
- AI/ML research
- Career development
- Insurance and vehicle maintenance
- Housing and appointments
- Personal schedules
- Daily responsibilities

Tasks support priorities, deadlines, completion timestamps,
status tracking, categories, and optional project associations.

## Database Access Layer

Python communicates with SQLite through a dedicated database
access layer.

```mermaid
flowchart TD
    A[Python Application] --> B[queries.py]
    B --> C[connection.py]
    C --> D[sqlite3 Engine]
    D --> E[(zenisky-dev.db)]
```

### Database Connection

The connection module establishes SQLite connections, enables
foreign key enforcement, and configures named-column access
through sqlite3.Row.

### Database Operations

| Function | Operation | SQL |
|---|---|---|
| get_connection() | Database connection | PRAGMA |
| get_categories() | Retrieve categories | SELECT |
| add_note() | Create notes | INSERT |
| get_notes() | Retrieve notes | SELECT / JOIN |
| update_note() | Modify notes | UPDATE |
| delete_note() | Remove notes | DELETE |

All write operations use parameterized SQL queries.

Create, Read, and Update have been manually tested.
Delete is implemented and requires final verification.

## Database Initialization

For a new development database:

```bash
cd backend/database

sqlite3 -bail zenisky-dev.db < schema.sql

sqlite3 -bail zenisky-dev.db < migrations/001_link_projects.sql
```

Run each migration only once per database.

Verify the database:

```bash
sqlite3 zenisky-dev.db ".tables"
sqlite3 zenisky-dev.db "PRAGMA foreign_key_check;"
```

Categories can then be populated using SQL INSERT statements.

## Privacy and Security

### Implemented

- Private GitHub repository
- Local SQLite storage
- Parameterized SQL queries
- SQL injection prevention through parameter binding
- Foreign key enforcement
- Database constraints
- Sensitive file exclusion through .gitignore

### Planned

- Encrypted database storage
- Authentication and authorization
- Secure session management
- Private VPN access
- Encrypted backups
- Input validation
- Security testing
- Local AI inference

Sensitive personal information must not be stored until
the required security protections have been implemented.

Personal databases, credentials, private notes, and backups
must never be committed to GitHub.

## AI Integration

The planned AI pipeline will process incoming notes locally.

```mermaid
flowchart TD
    A[Raw User Input] --> B[Local AI Model]
    B --> C[Structured JSON]
    C --> D[Python Validation]
    D --> E[Category Resolution]
    E --> F[Parameterized Queries]
    F --> G[(SQLite Database)]
```

The AI model will not execute SQL directly.

Planned capabilities:

- Automatic note classification
- Entity extraction
- Relationship suggestions
- Task extraction
- Semantic search
- Local question answering
- Personalized knowledge retrieval

## Development Roadmap

### Phase 1 — Infrastructure

- [x] Raspberry Pi setup
- [x] SSH configuration
- [x] Nginx installation
- [x] Git configuration
- [x] Private GitHub repository

### Phase 2 — Database Foundation

- [x] SQLite setup
- [x] Relational database design
- [x] Database schema
- [x] Database migration implementation
- [x] Python database connection
- [x] Note CRUD implementation
- [x] Parameterized SQL queries
- [ ] Complete database validation
- [ ] Automated database tests

### Phase 3 — Backend Development

- [ ] FastAPI setup
- [ ] REST API endpoints
- [ ] Data validation
- [ ] Error handling
- [ ] Service layer
- [ ] API testing

### Phase 4 — Security

- [ ] Encrypted storage
- [ ] Authentication
- [ ] Authorization
- [ ] Private networking
- [ ] Encrypted backups
- [ ] Security testing

### Phase 5 — User Interface

- [ ] Desktop dashboard
- [ ] Mobile-friendly interface
- [ ] Quick note capture
- [ ] People management
- [ ] Project and task management
- [ ] System monitoring

### Phase 6 — Artificial Intelligence

- [ ] Local AI model integration
- [ ] Automatic categorization
- [ ] Entity extraction
- [ ] Embeddings
- [ ] Semantic search
- [ ] Personal AI assistant

## Current Status

Database foundation and initial database access layer implemented.

Next milestone: FastAPI backend development.

## Author

**Tarik Duran Yucel**

Data Science | Machine Learning | Software Engineering

---

*Your mind. Your hardware. Your data.*

## Testing

Zenisky uses pytest and FastAPI TestClient for automated API testing.

- Health endpoint testing
- Category retrieval testing
- Full note CRUD testing
- Input validation testing
- Isolated temporary SQLite databases

Run tests:

    cd backend
    python -m pytest -v

    ## Zenisky Sentinel

A local-first security monitoring module.

Implemented features:
- API key authentication
- Timing-resistant key comparison
- Honeytoken detection
- Unauthorized request logging
- Persistent and rotating security logs
- Isolated automated security tests

Planned features:
- Username and password authentication
- Secure session management
- Rate limiting
- Security dashboard
- Frontend decoy tokens