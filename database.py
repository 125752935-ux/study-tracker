import sqlite3


def connect(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path):
    conn = connect(db_path)
    with open("setup.sql") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def create_task(db_path, title, subject, description):
    conn = connect(db_path)
    cur = conn.execute(
        "INSERT INTO tasks (title, subject, description) VALUES (?, ?, ?)",
        (title, subject, description),
    )
    conn.commit()
    conn.close()
    return cur.lastrowid


def get_task(db_path, task_id):
    conn = connect(db_path)
    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return task


def list_tasks(db_path):
    conn = connect(db_path)
    tasks = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
    return tasks