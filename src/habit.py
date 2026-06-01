from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import List, Optional


@dataclass
class Habit:
    """Represents a single habit and its completion history."""

    name: str
    description: str
    periodicity: str
    id: Optional[int] = None
    completed_dates: List[date] = field(default_factory=list)

    def mark_completed(self, d: Optional[date] = None) -> None:
        """Mark the habit as completed on a specific date or today."""
        if d is None:
            d = date.today()

        if d not in self.completed_dates:
            self.completed_dates.append(d)

    def calculate_streak(self, today: Optional[date] = None) -> int:
        """Calculate the current streak for daily or weekly habits."""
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
        """Convert the habit object into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "periodicity": self.periodicity,
            "completed_dates": [d.isoformat() for d in self.completed_dates],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Habit":
        """Create a Habit object from dictionary data."""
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
