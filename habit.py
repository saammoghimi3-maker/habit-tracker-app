from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import List, Optional


@dataclass
class Habit:
    name: str
    description: str
    periodicity: str   # "daily" or "weekly"
    id: Optional[int] = None
    completed_dates: List[date] = field(default_factory=list)

    def mark_completed(self, d: Optional[date] = None) -> None:
        if d is None:
            d = date.today()
        if d not in self.completed_dates:
            self.completed_dates.append(d)

    def calculate_streak(self, today: Optional[date] = None) -> int:
        if today is None:
            today = date.today()

        completed_set = set(self.completed_dates)
        streak = 0
        current = today

        if self.periodicity == "daily":
            while current in completed_set:
                streak += 1
                current -= timedelta(days=1)

        elif self.periodicity == "weekly":
            while current in completed_set:
                streak += 1
                current -= timedelta(days=7)

        return streak

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "periodicity": self.periodicity,
            "completed_dates": [d.isoformat() for d in self.completed_dates],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Habit":
        completed = [
            datetime.fromisoformat(s).date()
            for s in data.get("completed_dates", [])
        ]
        return cls(
            id=data.get("id"),
            name=data["name"],
            description=data["description"],
            periodicity=data["periodicity"],
            completed_dates=completed,
        )
