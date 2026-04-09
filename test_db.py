import os
import unittest
from manager import HabitManager
from sqlite_storage import SQLiteStorage


class TestDB(unittest.TestCase):
    TEST_DB = "test_habits.db"

    def setUp(self):
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)
        self.storage = SQLiteStorage(self.TEST_DB)
        self.manager = HabitManager(self.storage)

    def tearDown(self):
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)

    def test_create_habit(self):
        habit = self.manager.create_habit("Exercise", "Run 30 min", "daily")
        self.assertIsNotNone(habit.id)

    def test_mark_completion(self):
        habit = self.manager.create_habit("Read", "Read 20 pages", "daily")
        self.manager.mark_completed(habit.id)
        loaded = self.manager.get_habit(habit.id)
        self.assertEqual(len(loaded.completed_dates), 1)

    def test_seed_predefined_habits(self):
        self.manager.seed_predefined_habits()
        habits = self.manager.list_habits()
        self.assertEqual(len(habits), 5)


if __name__ == "__main__":
    unittest.main()
