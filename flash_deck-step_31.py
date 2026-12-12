# === Stage 31: Активность по дням недели ===
# Project: FlashDeck
from collections import Counter


def render_weekly_activity(
    activity_by_day, *, total_cards=None, weekday_order=("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
):
    """Render a text map of card activity grouped by weekday.

    ``activity_by_day`` maps a weekday label to the number of cards created
    on that day. ``total_cards`` is used to compute a simple share per day.
    Returns a list of human-readable lines suitable for terminal output.
    """
    if not activity_by_day:
        return ["Activity by day: (no data)"]

    counts = Counter(activity_by_day)
    lines = ["Activity by day:"]
    for label in weekday_order:
        count = counts.get(label, 0)
        bar = "#" * count
        lines.append(f"  {label:4} {bar}  {count}")
    if total_cards:
        lines.append(f"  total: {total_cards}")
    return lines


if __name__ == "__main__":
    sample = {"Mon": 3, "Tue": 1, "Wed": 4, "Thu": 0, "Fri": 2, "Sat": 5, "Sun": 1}
    for line in render_weekly_activity(sample, total_cards=16):
        print(line)
