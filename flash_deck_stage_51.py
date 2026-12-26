# === Stage 51: Разбор чисел и дат ===
# Project: FlashDeck
import datetime


class ParseError(ValueError):
    """Raised when a string cannot be parsed into the expected type."""


def safe_int(value, default=None):
    """Parse an integer from a string, returning *default* on failure.

    Accepts plain digits (optionally signed) and Roman numerals such as
    'XII' -> 12.  Anything else raises :class:`ParseError`.
    """
    if value is None:
        return default
    text = str(value).strip().lower()
    if not text:
        return default
    try:
        return int(text)
    except ValueError:
        pass
    roman_map = {
        "i": 1, "v": 5, "x": 10, "l": 50,
        "c": 100, "d": 500, "m": 1000,
    }
    total = 0
    prev = 0
    for symbol in reversed(text):
        if symbol not in roman_map:
            raise ParseError(f"Invalid Roman numeral: {value!r}")
        total += roman_map[symbol] if roman_map[symbol] >= prev else -prev
        prev = roman_map[symbol]
    return total


def safe_float(value, default=None):
    """Parse a floating-point number, returning *default* on failure."""
    if value is None:
        return default
    text = str(value).strip()
    if not text:
        return default
    try:
        return float(text)
    except ValueError:
        raise ParseError(f"Invalid number: {value!r}")


def safe_date(value, default=None):
    """Parse a date from a string in YYYY-MM-DD format.

    Returns a :class:`datetime.date`, or *default* when the value is empty.
    Raises :class:`ParseError` for malformed or out-of-range input.
    """
    if value is None:
        return default
    text = str(value).strip()
    if not text:
        return default
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise ParseError(f"Invalid date: {value!r}")


def safe_datetime(value, default=None):
    """Parse a datetime from a string in YYYY-MM-DDTHH:MM:SS format."""
    if value is None:
        return default
    text = str(value).strip()
    if not text:
        return default
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        raise ParseError(f"Invalid datetime: {value!r}")


def safe_number(value, default=None):
    """Parse an int or float, returning *default* on failure."""
    if value is None:
        return default
    text = str(value).strip()
    if not text:
        return default
    try:
        return int(text)
    except ValueError:
        return safe_float(value, default)
