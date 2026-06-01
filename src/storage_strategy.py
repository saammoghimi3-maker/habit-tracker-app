from abc import ABC, abstractmethod


class StorageStrategy(ABC):
    """Abstract base class defining the required storage operations."""

    @abstractmethod
    def save_habit(self, habit):
        """Save or update a habit."""
        pass

    @abstractmethod
    def get_habit(self, habit_id):
        """Retrieve a habit by its ID."""
        pass

    @abstractmethod
    def list_habits(self):
        """Return all stored habits."""
        pass

    @abstractmethod
    def delete_habit(self, habit_id):
        """Delete a habit by its ID."""
        pass

    @abstractmethod
    def add_completion(self, habit_id, date_iso):
        """Add a completion date for a habit."""
        pass

    @abstractmethod
    def list_completions(self, habit_id):
        """Return all completion dates for a habit."""
        pass
