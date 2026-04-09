from abc import ABC, abstractmethod


class StorageStrategy(ABC):

    @abstractmethod
    def save_habit(self, habit):
        pass

    @abstractmethod
    def get_habit(self, habit_id):
        pass

    @abstractmethod
    def list_habits(self):
        pass

    @abstractmethod
    def delete_habit(self, habit_id):
        pass

    @abstractmethod
    def add_completion(self, habit_id, date_iso):
        pass

    @abstractmethod
    def list_completions(self, habit_id):
        pass
