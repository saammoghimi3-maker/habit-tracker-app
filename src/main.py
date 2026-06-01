from datetime import datetime, date
from src.manager import HabitManager
from src.sqlite_storage import SQLiteStorage
# from src.json_storage import JSONStorage


def menu():
    """Print the command line menu."""
    print("\nHabit Tracker")
    print("1) Create new habit")
    print("2) List habits")
    print("3) Mark habit as completed")
    print("4) Show streak")
    print("5) Delete habit")
    print("0) Exit")


def main():
    """Run the Habit Tracker command line application."""
    manager = HabitManager(SQLiteStorage())
    # manager = HabitManager(JSONStorage())

    manager.seed_predefined_habits()

    while True:
        menu()
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Habit name: ").strip()
            description = input("Description: ").strip()
            periodicity = input("Periodicity (daily/weekly): ").strip().lower()

            if periodicity not in ("daily", "weekly"):
                print("Invalid periodicity. Please enter 'daily' or 'weekly'.")
                continue

            habit = manager.create_habit(name, description, periodicity)
            print(f"Habit created with id={habit.id}")

        elif choice == "2":
            habits = manager.list_habits()

            if not habits:
                print("No habits found.")
            else:
                for habit in habits:
                    print(
                        f"[{habit.id}] {habit.name} "
                        f"({habit.periodicity}) - {habit.description} | "
                        f"completions={len(habit.completed_dates)}"
                    )

        elif choice == "3":
            try:
                habit_id = int(input("Habit id: ").strip())
                date_str = input(
                    "Date (YYYY-MM-DD) or blank for today: "
                ).strip()

                if date_str == "":
                    completion_date = date.today()
                else:
                    completion_date = datetime.fromisoformat(date_str).date()

                success = manager.mark_completed(habit_id, completion_date)

                if success:
                    print("Habit marked as completed.")
                else:
                    print("Habit not found.")

            except ValueError:
                print("Invalid input. Please enter a valid number or date.")

        elif choice == "4":
            try:
                habit_id = int(input("Habit id: ").strip())
                streak = manager.streak(habit_id)
                print(f"Current streak: {streak}")

            except ValueError:
                print("Invalid habit id.")

        elif choice == "5":
            try:
                habit_id = int(input("Habit id: ").strip())
                deleted = manager.delete_habit(habit_id)

                if deleted:
                    print("Habit deleted.")
                else:
                    print("Habit not found.")

            except ValueError:
                print("Invalid habit id.")

        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please select a valid menu option.")


if __name__ == "__main__":
    main()
