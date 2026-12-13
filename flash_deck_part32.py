# === Stage 32: Рекомендации ===
# Project: FlashDeck
from datetime import datetime, timedelta


def recommend_next_action(card, now=None):
    """Return a suggestion string for the next action on a card.

    The recommendation is based on the card's current state:
      * due date  -> schedule the next review interval (SM-2 style).
      * not due   -> keep the card in the new learner queue.

    Parameters
    ----------
    card : dict
        Must contain 'due' (ISO date string or datetime, None if new),
        'reps' (int), 'lapses' (int), and 'interval' (days, float).
    now : datetime, optional
        Reference time; defaults to the current local time.

    Returns
    -------
    str
        Human readable recommendation.
    """
    if now is None:
        now = datetime.now()

    due = _parse_date(card.get("due"))
    reps = int(card.get("reps", 0))
    lapses = int(card.get("lapses", 0))

    if due is None:
        return "new-card: add to learning queue, study soon"

    if due > now:
        days_left = (due - now).days
        if days_left <= 0:
            return "due-soon: review now"
        return f"due-in-{days_left}d: no action needed"

    interval = _next_interval(lapses, reps)
    due = now + timedelta(days=interval)
    return f"due-in-{interval}d: graded again, next due {due.date().isoformat()}"


def _parse_date(value):
    """Convert a stored due value into a datetime, or None if not due."""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    text = str(value).strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%S.%f"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(text)
    except ValueError:
        return None


def _next_interval(lapses, reps):
    """Compute the next review interval in days for a graded card.

    Uses a simplified SM-2 schedule:
      * first correct answer (0 lapses) -> 1 day
      * subsequent correct answers       -> 3, 7, 14, 30, 60 days
      * each lapse resets the schedule   -> 1 day and bumps reps
    """
    if lapses > 0:
        return 1
    if reps <= 1:
        return 1
    if reps == 2:
        return 3
    if reps == 3:
        return 7
    if reps == 4:
        return 14
    if reps == 5:
        return 30
    if reps == 6:
        return 60
    return 60
