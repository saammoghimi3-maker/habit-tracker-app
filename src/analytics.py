def streaks_for_all(manager):
    """Return the current streak for every habit."""
    result = {}

    for habit in manager.list_habits():
        if habit.id is not None:
            result[habit.id] = habit.calculate_streak()

    return result


def completion_counts(manager):
    """Return the number of completions for every habit."""
    result = {}

    for habit in manager.list_habits():
        if habit.id is not None:
            result[habit.id] = len(habit.completed_dates)

    return result


def top_habits_by_completions(manager, n=3):
    """Return the top habits ordered by number of completions."""
    counts = completion_counts(manager)

    sorted_counts = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_counts[:n]


def habits_by_periodicity(manager, periodicity):
    """Return all habits that match a given periodicity."""
    return [
        habit for habit in manager.list_habits()
        if habit.periodicity == periodicity
    ]
