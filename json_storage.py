import json
from pathlib import Path
from datetime import datetime
from habit import Habit
from storage_strategy import StorageStrategy


class JSONStorage(StorageStrategy):
    def __init__(self, filename="habits.json"):
        self.filename = Path(filename)
        if not self.filename.exists():
            self.filename.write_text("[]", encoding="utf-8")

    def _read_all(self):
        return json.loads(self.filename.read_text(encoding="utf-8"))

    def _write_all(self, data):
        self.filename.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def save_habit(self, habit):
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
        data = self._read_all()
        for item in data:
            if item.get("id") == habit_id:
                return Habit.from_dict(item)
        return None

    def list_habits(self):
        return [Habit.from_dict(item) for item in self._read_all()]

    def delete_habit(self, habit_id):
        data = self._read_all()
        new_data = [item for item in data if item.get("id") != habit_id]
        deleted = len(new_data) != len(data)
        self._write_all(new_data)
        return deleted

    def add_completion(self, habit_id, date_iso):
        datetime.fromisoformat(date_iso)
        habit = self.get_habit(habit_id)
        if habit is None:
            return
        habit.mark_completed(datetime.fromisoformat(date_iso).date())
        self.save_habit(habit)

    def list_completions(self, habit_id):
        habit = self.get_habit(habit_id)
        if habit is None:
            return []
        return [d.isoformat() for d in habit.completed_dates]
