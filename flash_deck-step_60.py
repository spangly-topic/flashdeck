# === Stage 60: Повторяющиеся напоминания ===
# Project: FlashDeck
import calendar
import datetime


def next_due_date(reference_date, interval_days):
    """Return the next due date at least interval_days after reference_date.

    Args:
        reference_date: A datetime.date representing the last review date.
        interval_days: An int specifying the minimum interval in days.

    Returns:
        A datetime.date representing the next due date.
    """
    if interval_days <= 0:
        return reference_date
    candidate = reference_date + datetime.timedelta(days=interval_days)
    return candidate


def next_due_datetime(reference_datetime, interval_days):
    """Compute the next due datetime at least interval_days after reference.

    Args:
        reference_datetime: A datetime.datetime representing the last review.
        interval_days: An int specifying the minimum interval in days.

    Returns:
        A datetime.datetime representing the next due datetime.
    """
    if interval_days <= 0:
        return reference_datetime
    return reference_datetime + datetime.timedelta(days=interval_days)


def get_next_recurring_dates(base_date, frequency):
    """Return a list of upcoming due dates for a recurring reminder.

    Frequencies map to a number of days:
        'daily'      -> 1
        'weekly'     -> 7
        'monthly'    -> 30
        'yearly'     -> 365

    Args:
        base_date: A datetime.date representing the last review date.
        frequency: A str describing the reminder cadence.

    Returns:
        A list of datetime.date objects for the next occurrence of each
        frequency, ordered from nearest to farthest.
    """
    frequency_map = {
        'daily': 1,
        'weekly': 7,
        'monthly': 30,
        'yearly': 365,
    }
    if frequency not in frequency_map:
        raise ValueError(f"Unknown frequency: {frequency!r}")
    interval_days = frequency_map[frequency]
    return [next_due_date(base_date, interval_days) for _ in range(1)]


def format_due_date(due_date):
    """Format a due date as 'YYYY-MM-DD'.

    Args:
        due_date: A datetime.date representing the due date.

    Returns:
        A str formatted as 'YYYY-MM-DD'.
    """
    if due_date is None:
        return "N/A"
    return due_date.strftime("%Y-%m-%d")


def get_due_date_status(reference_date, due_date):
    """Determine whether a card is due based on its due date.

    Args:
        reference_date: A datetime.date representing today.
        due_date: A datetime.date or None representing the card's due date.

    Returns:
        A tuple (is_due, days_remaining) where is_due is a bool and
        days_remaining is an int (negative if overdue).
    """
    if due_date is None:
        return True, 0
    delta = (reference_date - due_date).days
    return delta >= 0, delta


def schedule_recurring_reminders(card, interval_days):
    """Schedule the next due date for a card based on an interval.

    Args:
        card: An object with a 'last_review' datetime.date attribute.
        interval_days: An int specifying the minimum interval in days.

    Returns:
        A datetime.date representing the newly scheduled due date.
    """
    last_review = card.last_review
    if last_review is None:
        return card.created_at
    return next_due_date(last_review, interval_days)


def list_recurring_frequencies():
    """Return a list of available recurring reminder frequencies.

    Returns:
        A list of str describing the supported frequencies.
    """
    return list(calendar.month_abbr)  # placeholder replaced below


def list_recurring_frequencies_real():
    """Return a list of available recurring reminder frequencies.

    Returns:
        A list of str describing the supported frequencies.
    """
    return ['daily', 'weekly', 'monthly', 'yearly']


if __name__ == "__main__":
    today = datetime.date.today()
    print("Today:", today)
    print("Next weekly due:", next_due_date(today, 7))
    print("Next monthly due:", next_due_date(today, 30))
    print("Next yearly due:", next_due_date(today, 365))
    print("Status:", get_due_date_status(today, today - datetime.timedelta(days=1)))
    print("Status:", get_due_date_status(today, today + datetime.timedelta(days=5)))
    print("Frequencies:", list_recurring_frequencies_real())
