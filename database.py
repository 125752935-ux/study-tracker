import sqlite3
from pathlib import Path

SCHEMA_FILE = Path(__file__).with_name("setup.sql")


def _connect(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path):
    conn = _connect(db_path)
    conn.executescript(SCHEMA_FILE.read_text())
    conn.commit()
    conn.close()


def create_task(db_path, title, subject, description):
    conn = _connect(db_path)
    cur = conn.execute(
        "INSERT INTO tasks (title, subject, description) VALUES (?, ?, ?)",
        (title, subject, description),
    )
    conn.commit()
    task_id = cur.lastrowid
    conn.close()
    return task_id


def get_task(db_path, task_id):
    conn = _connect(db_path)
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return row


def list_tasks(db_path):
    conn = _connect(db_path)
    rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
    return rows