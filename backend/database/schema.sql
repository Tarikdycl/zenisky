PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS categories (
	id INTEGER PRIMARY KEY,
	name TEXT NOT NULL UNIQUE );

CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

CREATE TABLE IF NOT EXISTS people (
    id INTEGER PRIMARY KEY,
    alias TEXT NOT NULL UNIQUE,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    occurred_at TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS observations (
    id INTEGER PRIMARY KEY,
    note_id INTEGER NOT NULL,
    person_id INTEGER,
    event_id INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (note_id) REFERENCES notes(id),
    FOREIGN KEY (person_id) REFERENCES people(id),
    FOREIGN KEY (event_id) REFERENCES events(id)
);

CREATE TABLE IF NOT EXISTS event_people (
    event_id INTEGER NOT NULL,
    person_id INTEGER NOT NULL,

    PRIMARY KEY (event_id, person_id),

    FOREIGN KEY (event_id) REFERENCES events(id),
    FOREIGN KEY (person_id) REFERENCES people(id)
);

CREATE TABLE IF NOT EXISTS organizations (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    type TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS person_affiliations (
    id INTEGER PRIMARY KEY,
    person_id INTEGER NOT NULL,
    organization_id INTEGER,
    status TEXT NOT NULL,
    role TEXT,
    field TEXT,
    education_year INTEGER,
    start_date TEXT,
    end_date TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (person_id) REFERENCES people(id),
    FOREIGN KEY (organization_id) REFERENCES organizations(id)
);
CREATE TABLE IF NOT EXISTS astrology (
    person_id INTEGER PRIMARY KEY,
    birth_date TEXT,
    birth_time TEXT,
    birth_place TEXT,
    sun_sign TEXT,
    moon_sign TEXT,
    rising_sign TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (person_id) REFERENCES people(id)
);

CREATE TABLE IF NOT EXISTS numerology (
    person_id INTEGER PRIMARY KEY,
    life_path_number INTEGER,
    soul_urge_number INTEGER,
    expression_number INTEGER,
    personality_number INTEGER,
    birthday_number INTEGER,
    calculation_method TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (person_id) REFERENCES people(id)
);

CREATE TABLE IF NOT EXISTS numerology_years (
    person_id INTEGER NOT NULL,
    year INTEGER NOT NULL,
    personal_year INTEGER NOT NULL,

    PRIMARY KEY (person_id, year),

    FOREIGN KEY (person_id) REFERENCES people(id)
);
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'planned',
    start_date TEXT,
    target_date TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    category_id INTEGER NOT NULL,
    project_id INTEGER,
    note_id INTEGER,
    priority INTEGER NOT NULL DEFAULT 2
        CHECK (priority BETWEEN 1 AND 3),
    status TEXT NOT NULL DEFAULT 'pending'
        CHECK (status IN (
            'pending', 'in_progress',
            'completed', 'cancelled'
        )),
    due_at TEXT,
    completed_at TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (category_id) REFERENCES categories(id),
    FOREIGN KEY (project_id) REFERENCES projects(id),
    FOREIGN KEY (note_id) REFERENCES notes(id)
);
CREATE TABLE IF NOT EXISTS network_contacts (
    person_id INTEGER PRIMARY KEY,
    meeting_context TEXT,
    last_contact_at TEXT,
    next_follow_up_at TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (person_id) REFERENCES people(id)
);

CREATE TABLE IF NOT EXISTS tags (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS note_tags (
    note_id INTEGER NOT NULL,
    tag_id INTEGER NOT NULL,

    PRIMARY KEY (note_id, tag_id),

    FOREIGN KEY (note_id) REFERENCES notes(id),
    FOREIGN KEY (tag_id) REFERENCES tags(id)
);

CREATE TABLE IF NOT EXISTS note_people (
    note_id INTEGER NOT NULL,
    person_id INTEGER NOT NULL,

    PRIMARY KEY (note_id, person_id),

    FOREIGN KEY (note_id) REFERENCES notes(id),
    FOREIGN KEY (person_id) REFERENCES people(id)
);
CREATE TABLE IF NOT EXISTS note_events (
    note_id INTEGER NOT NULL,
    event_id INTEGER NOT NULL,

    PRIMARY KEY (note_id, event_id),

    FOREIGN KEY (note_id) REFERENCES notes(id),
    FOREIGN KEY (event_id) REFERENCES events(id)
);
