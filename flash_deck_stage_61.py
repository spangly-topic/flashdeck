# === Stage 61: Ближайшая неделя ===
# Project: FlashDeck
from datetime import date, timedelta

# FlashDeck planner: schedules "due" reviews over the next 7 days.
# Self-contained module. No external references.

DAYS_AHEAD = 7


def _parse_review_date(raw):
    """Convert a stored review date string into a date object."""
    return date.fromisoformat(raw)


def _bucket_by_day(reviews, start, end):
    """Group due reviews by calendar day between start and end inclusive."""
    schedule = {}
    for review in reviews:
        due = _parse_review_date(review["due_date"])
        if start <= due <= end:
            schedule.setdefault(due, []).append(review)
    return schedule


def build_weekly_plan(reviews, today):
    """Return a list of (day, index, list_of_reviews) for the next 7 days."""
    plan = []
    for offset in range(DAYS_AHEAD):
        day = today + timedelta(days=offset)
        grouped = _bucket_by_day(reviews, today, day)
        plan.append((day, offset, grouped.get(day, [])))
    return plan


def format_weekly_plan(plan, today):
    """Render the weekly plan as a human-readable block of text."""
    lines = []
    lines.append(f"FlashDeck study plan ({today.isoformat()})")
    lines.append("=" * 36)
    for day, offset, reviews in plan:
        due_today = offset == 0
        label = "TODAY" if due_today else day.isoformat()
        count = len(reviews)
        if count == 0:
            lines.append(f"{label}: no due reviews")
        else:
            cards = ", ".join(
                f"{c['deck']} - {c['question'][:30]}" for c in reviews
            )
            lines.append(f"{label}: {count} due")
            lines.append(f"    - {cards}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample_reviews = [
        {"deck": "Math", "question": "What is 2+2?", "due_date": "2025-01-10"},
        {"deck": "History", "question": "Who wrote Hamlet?", "due_date": "2025-01-11"},
        {"deck": "Science", "question": "Speed of light?", "due_date": "2025-01-12"},
        {"deck": "Math", "question": "Derivative of x^2?", "due_date": "2025-01-15"},
    ]
    today = date(2025, 1, 10)
    plan = build_weekly_plan(sample_reviews, today)
    print(format_weekly_plan(plan, today))
