import os
import unittest
from datetime import date, timedelta
from manager import HabitManager
from sqlite_storage import SQLiteStorage
from analytics import streaks_for_all, completion_counts


class TestAnalytics(unittest.TestCase):
    TEST_DB = "test_analytics.db"

    def setUp(self):
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)
        self.manager = HabitManager(SQLiteStorage(self.TEST_DB))

    def tearDown(self):
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)

    def test_daily_streak(self):
        habit = self.manager.create_habit("Exercise", "Run", "daily")
        today = date.today()

        self.manager.mark_completed(habit.id, today)
        self.manager.mark_completed(habit.id, today - timedelta(days=1))
        self.manager.mark_completed(habit.id, today - timedelta(days=2))

        streaks = streaks_for_all(self.manager)
        self.assertEqual(streaks[habit.id], 3)

    def test_completion_count(self):
        habit = self.manager.create_habit("Read", "Book", "daily")
        self.manager.mark_completed(habit.id)
        self.manager.mark_completed(habit.id)

        counts = completion_counts(self.manager)
        self.assertEqual(counts[habit.id], 1)


if __name__ == "__main__":
    unittest.main()
