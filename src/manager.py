import json
from pathlib import Path
from datetime import date
from src.habit import Habit
from src.storage_strategy import StorageStrategy


class HabitManager:
    """Handles business logic for creating, managing, and tracking habits."""

    def __init__(self, storage: StorageStrategy):
        """Initialize the manager with a selected storage strategy."""
        self.storage = storage

    def create_habit(self, name, description, periodicity):
        """Create and store a new habit."""
        habit = Habit(
            name=name,
            description=description,
            periodicity=periodicity
        )

        self.storage.save_habit(habit)
        return habit

    def seed_predefined_habits(self, fixture_path="data/predefined_habits.json"):
        """Load predefined habits from fixture data if storage is empty."""
        existing = self.storage.list_habits()

        if existing:
            return

        path = Path(fixture_path)

        if not path.exists():
            raise FileNotFoundError(f"Fixture file not found: {fixture_path}")

        with path.open("r", encoding="utf-8") as file:
            predefined = json.load(file)

        for item in predefined:
            self.create_habit(
                item["name"],
                item["description"],
                item["periodicity"]
            )

    def list_habits(self):
        """Return all habits."""
        return self.storage.list_habits()

    def get_habit(self, habit_id):
        """Return one habit by ID."""
        return self.storage.get_habit(habit_id)

    def mark_completed(self, habit_id, day=None):
        """Mark a habit as completed for a given date or today."""
        habit = self.storage.get_habit(habit_id)

        if habit is None:
            return False

        if day is None:
            day = date.today()

        self.storage.add_completion(habit_id, day.isoformat())
        return True

    def delete_habit(self, habit_id):
        """Delete a habit by ID."""
        return self.storage.delete_habit(habit_id)

    def streak(self, habit_id):
        """Return the current streak for one habit."""
        habit = self.storage.get_habit(habit_id)

        if habit:
            return habit.calculate_streak()

        return 0
