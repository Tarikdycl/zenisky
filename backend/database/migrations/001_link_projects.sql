PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

ALTER TABLE projects
ADD COLUMN category_id INTEGER
REFERENCES categories(id);

ALTER TABLE notes
ADD COLUMN project_id INTEGER
REFERENCES projects(id);

COMMIT;
