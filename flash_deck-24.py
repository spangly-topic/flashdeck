# === Stage 24: Серии по дням ===
# Project: FlashDeck
from collections import defaultdict


def find_consecutive_day_runs(records, days_field):
    """Group consecutive-day actions into runs and return them sorted by start."""
    days = sorted(
        {record.get(days_field) for record in records if record.get(days_field)}
    )
    runs = []
    current = [days[0]] if days else []
    for day in days[1:]:
        if day - current[-1] == 1:
            current.append(day)
        else:
            runs.append(current)
            current = [day]
    if current:
        runs.append(current)
    return runs


def longest_consecutive_run(records, days_field):
    """Return the length of the longest consecutive-day run."""
    runs = find_consecutive_day_runs(records, days_field)
    return max((len(run) for run in runs), default=0)


def consecutive_run_stats(records, days_field):
    """Summarize consecutive-day runs for a set of card actions."""
    runs = find_consecutive_day_runs(records, days_field)
    if not runs:
        return {"count": 0, "longest": 0, "total_days": 0, "total_days_in_runs": 0}
    total_days = sum(len(run) for run in runs)
    total_days_in_runs = sum(
        run[0] + (run[-1] - run[0]) for run in runs
    )
    return {
        "count": len(runs),
        "longest": max((len(run) for run in runs), default=0),
        "shortest": min((len(run) for run in runs), default=0),
        "average": round(total_days / len(runs), 2),
        "longest_start": runs[max(range(len(runs)), key=lambda i: len(runs[i]))][0],
        "longest_end": runs[max(range(len(runs)), key=lambda i: len(runs[i]))][-1],
        "total_days": total_days,
        "total_days_in_runs": total_days_in_runs,
        "gap_days": total_days - total_days_in_runs,
    }


def streak_from_cards(cards, actions_field, days_field):
    """Compute the current streak: consecutive days with actions on the card."""
    grouped = defaultdict(set)
    for card in cards:
        actions = card.get(actions_field, [])
        for action in actions:
            if action.get(days_field):
                grouped[card.get(days_field)].add(action.get(days_field))
    runs = find_consecutive_day_runs(grouped.keys(), days_field)
    if not runs:
        return 0
    streak = 0
    for run in runs:
        if run[-1] == max(grouped.keys()):
            streak = len(run)
    return streak
