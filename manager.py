from datetime import date
from habit import Habit
from storage_strategy import StorageStrategy


class HabitManager:
    def __init__(self, storage: StorageStrategy):
        self.storage = storage

    def create_habit(self, name, description, periodicity):
        habit = Habit(
            name=name,
            description=description,
            periodicity=periodicity
        )
        self.storage.save_habit(habit)
        return habit

    def seed_predefined_habits(self):
        existing = self.storage.list_habits()
        if existing:
            return

        predefined = [
            ("Drink Water", "Drink enough water every day", "daily"),
            ("Exercise", "Do at least 30 minutes of exercise", "daily"),
            ("Read", "Read 20 pages of a book", "daily"),
            ("Clean Room", "Tidy and clean the room once a week", "weekly"),
            ("Plan Week", "Review and plan the upcoming week", "weekly"),
        ]

        for name, description, periodicity in predefined:
            self.create_habit(name, description, periodicity)

    def list_habits(self):
        return self.storage.list_habits()

    def get_habit(self, habit_id):
        return self.storage.get_habit(habit_id)

    def mark_completed(self, habit_id, day=None):
        habit = self.storage.get_habit(habit_id)
        if habit is None:
            return False

        if day is None:
            day = date.today()

        self.storage.add_completion(habit_id, day.isoformat())
        return True

    def delete_habit(self, habit_id):
        return self.storage.delete_habit(habit_id)

    def streak(self, habit_id):
        habit = self.storage.get_habit(habit_id)
        if habit:
            return habit.calculate_streak()
        return 0
