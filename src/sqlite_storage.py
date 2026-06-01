from datetime import datetime
from src.habit import Habit
from src.storage_strategy import StorageStrategy
from src.db import init_db, get_conn, DB_NAME


class SQLiteStorage(StorageStrategy):
    """SQLite implementation of the storage strategy."""

    def __init__(self, db_name=DB_NAME):
        """Initialize the SQLite database."""
        self.db_name = db_name
        init_db(self.db_name)

    def save_habit(self, habit):
        """Save a new habit or update an existing habit."""
        with get_conn(self.db_name) as conn:
            cur = conn.cursor()

            if habit.id is None:
                cur.execute(
                    "INSERT INTO habits (name, description, periodicity) VALUES (?, ?, ?)",
                    (habit.name, habit.description, habit.periodicity)
                )
                habit.id = cur.lastrowid
            else:
                cur.execute(
                    "UPDATE habits SET name=?, description=?, periodicity=? WHERE id=?",
                    (habit.name, habit.description, habit.periodicity, habit.id)
                )

        return habit.id

    def get_habit(self, habit_id):
        """Retrieve one habit and its completion dates."""
        with get_conn(self.db_name) as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, name, description, periodicity FROM habits WHERE id=?",
                (habit_id,)
            )
            row = cur.fetchone()

        if row is None:
            return None

        hid, name, description, periodicity = row

        completed_dates = [
            datetime.fromisoformat(d).date()
            for d in self.list_completions(hid)
        ]

        return Habit(
            id=hid,
            name=name,
            description=description,
            periodicity=periodicity,
            completed_dates=completed_dates
        )

    def list_habits(self):
        """Return all habits ordered by ID."""
        with get_conn(self.db_name) as conn:
            cur = conn.cursor()
            cur.execute("SELECT id FROM habits ORDER BY id ASC")
            rows = cur.fetchall()

        return [
            self.get_habit(row[0])
            for row in rows
            if self.get_habit(row[0]) is not None
        ]

    def delete_habit(self, habit_id):
        """Delete a habit by ID."""
        with get_conn(self.db_name) as conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM habits WHERE id=?", (habit_id,))
            return cur.rowcount > 0

    def add_completion(self, habit_id, date_iso):
        """Add a completion date for a habit."""
        datetime.fromisoformat(date_iso)

        with get_conn(self.db_name) as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT OR IGNORE INTO completions (habit_id, date_iso) VALUES (?, ?)",
                (habit_id, date_iso)
            )

    def list_completions(self, habit_id):
        """Return completion dates for a habit."""
        with get_conn(self.db_name) as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT date_iso FROM completions WHERE habit_id=? ORDER BY date_iso ASC",
                (habit_id,)
            )
            rows = cur.fetchall()

        return [row[0] for row in rows]
