CREATE TABLE IF NOT EXISTS tasks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL CHECK (length(title) <= 50),
    subject     TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT ''
);