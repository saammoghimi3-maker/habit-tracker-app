import os
import unittest
from datetime import date, timedelta

from src.manager import HabitManager
from src.sqlite_storage import SQLiteStorage
from src.analytics import (
    streaks_for_all,
    completion_counts,
    top_habits_by_completions,
    habits_by_periodicity
)


class TestAnalytics(unittest.TestCase):
    """Tests for analytics functions."""

    TEST_DB = "test_analytics.db"

    def setUp(self):
        """Create a clean test database before each test."""
        if os.path.exists(self.TEST_DB):
            os.remove(self.TEST_DB)

        self.manager = HabitManager(SQLiteStorage(self.TEST_DB))

    def tearDown(self):
        """Remove the test database after each test."""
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

    def test_top_habits_by_completions(self):
        habit1 = self.manager.create_habit("Read", "Book", "daily")
        habit2 = self.manager.create_habit("Exercise", "Run", "daily")

        self.manager.mark_completed(habit1.id)
        self.manager.mark_completed(habit2.id)

        top_habits = top_habits_by_completions(self.manager, n=2)

        self.assertEqual(len(top_habits), 2)

    def test_habits_by_periodicity(self):
        self.manager.create_habit("Exercise", "Run", "daily")
        self.manager.create_habit("Clean Room", "Clean", "weekly")

        daily_habits = habits_by_periodicity(self.manager, "daily")
        weekly_habits = habits_by_periodicity(self.manager, "weekly")

        self.assertEqual(len(daily_habits), 1)
        self.assertEqual(len(weekly_habits), 1)


if __name__ == "__main__":
    unittest.main()
