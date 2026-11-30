# === Stage 14: Быстрые фильтры ===
# Project: FlashDeck
from datetime import datetime, date as date_cls


def _parse_date(value):
    if value is None:
        return None
    if isinstance(value, date_cls):
        return value
    text = value.strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def is_due_today(records, today=None):
    if today is None:
        today = date_cls.today()
    return [
        record for record in records
        if _parse_date(record.get("due_date")) == today
    ]


def is_due_this_week(records, now=None):
    if now is None:
        now = datetime.now()
    start = now.date()
    end = start + date_cls.today().timetuple()
    end = start + date_cls(7).toordinal() - start.toordinal()
    due_dates = [
        _parse_date(record.get("due_date"))
        for record in records
        if record.get("due_date") is not None
    ]
    due_dates = [d for d in due_dates if d is not None]
    return [
        record for record in records
        if start <= _parse_date(record.get("due_date")) <= end
    ]


def is_overdue(records):
    today = date_cls.today()
    return [
        record for record in records
        if _parse_date(record.get("due_date")) is not None
        and _parse_date(record.get("due_date")) < today
    ]
