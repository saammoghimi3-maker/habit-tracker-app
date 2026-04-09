def streaks_for_all(manager):
    result = {}
    for habit in manager.list_habits():
        if habit.id is not None:
            result[habit.id] = habit.calculate_streak()
    return result


def completion_counts(manager):
    result = {}
    for habit in manager.list_habits():
        if habit.id is not None:
            result[habit.id] = len(habit.completed_dates)
    return result


def top_habits_by_completions(manager, n=3):
    counts = completion_counts(manager)
    sorted_counts = sorted(
        counts.items(), key=lambda item: item[1], reverse=True)
    return sorted_counts[:n]
