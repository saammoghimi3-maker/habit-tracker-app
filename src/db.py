import sqlite3
from contextlib import contextmanager

DB_NAME = "habits.db"


def init_db(db_name=DB_NAME):
    """Create the database tables if they do not already exist."""
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()

    cur.execute("PRAGMA foreign_keys = ON;")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS habits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT NOT NULL,
        periodicity TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS completions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habit_id INTEGER NOT NULL,
        date_iso TEXT NOT NULL,
        UNIQUE(habit_id, date_iso),
        FOREIGN KEY(habit_id) REFERENCES habits(id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()


@contextmanager
def get_conn(db_name=DB_NAME):
    """Open a database connection and close it automatically."""
    conn = sqlite3.connect(db_name)
    conn.execute("PRAGMA foreign_keys = ON;")

    try:
        yield conn
        conn.commit()
    finally:
        conn.close()
