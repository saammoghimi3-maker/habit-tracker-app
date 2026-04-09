from counter import Counter
from db import get_db, add_counter, increment_counter, get_counter_date
from analyse import calculate_count


class TestCounter:

    def setup_method(self):
        self.db = get_db("test.db")
        add_counter(self.db, "test_counter_1", "test description_1")
        increment_counter(self.db, "test_counter_1", "2021-12-06")
        increment_counter(self.db, "test_counter_1", "2021-12-07")

        increment_counter(self.db, "test_counter_1", "2021-12-09")
        increment_counter(self.db, "test_counter_1", "2021-12-10")

    def test_counter(self):
        counter = Counter("test_counter_1", "test_description_1")
        counter.store(self.db)
        counter.increment()
        counter.add_event(self.db)
        counter.reset()
        counter.increment()

    def test_db_counter(self):
        data = get_counter_date(self.db, "test_counter")
        assert len(data) == 4

        Count = calculate_count(self.db, "test_counter")
        assert Count == 4

    def teardown_method(self):
        try:
            self.db.close()
        except Exception:
            pass
        import os
        if os.path.exists("test.db"):
            os.remove("test.db")
