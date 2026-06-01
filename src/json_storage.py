import json
from pathlib import Path
from datetime import datetime
from src.habit import Habit
from src.storage_strategy import StorageStrategy


class JSONStorage(StorageStrategy):
    """JSON file implementation of the storage strategy."""

    def __init__(self, filename="habits.json"):
        """Create the JSON file if it does not exist."""
        self.filename = Path(filename)

        if not self.filename.exists():
            self.filename.write_text("[]", encoding="utf-8")

    def _read_all(self):
        """Read all habit data from the JSON file."""
        return json.loads(self.filename.read_text(encoding="utf-8"))

    def _write_all(self, data):
        """Write all habit data to the JSON file."""
        self.filename.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def save_habit(self, habit):
        """Save or update a habit in the JSON file."""
        data = self._read_all()

        if habit.id is None:
            next_id = max([item.get("id", 0) for item in data], default=0) + 1
            habit.id = next_id
            data.append(habit.to_dict())
        else:
            updated = False

            for i, item in enumerate(data):
                if item.get("id") == habit.id:
                    data[i] = habit.to_dict()
                    updated = True
                    break

            if not updated:
                data.append(habit.to_dict())

        self._write_all(data)
        return habit.id

    def get_habit(self, habit_id):
        """Retrieve a habit by ID."""
        for item in self._read_all():
            if item.get("id") == habit_id:
                return Habit.from_dict(item)

        return None

    def list_habits(self):
        """Return all habits from the JSON file."""
        return [Habit.from_dict(item) for item in self._read_all()]

    def delete_habit(self, habit_id):
        """Delete a habit from the JSON file."""
        data = self._read_all()
        new_data = [item for item in data if item.get("id") != habit_id]

        self._write_all(new_data)
        return len(new_data) != len(data)

    def add_completion(self, habit_id, date_iso):
        """Add a completion date to a habit."""
        datetime.fromisoformat(date_iso)

        habit = self.get_habit(habit_id)

        if habit is None:
            return

        habit.mark_completed(datetime.fromisoformat(date_iso).date())
        self.save_habit(habit)

    def list_completions(self, habit_id):
        """Return completion dates for a habit."""
        habit = self.get_habit(habit_id)

        if habit is None:
            return []

        return [d.isoformat() for d in habit.completed_dates]
