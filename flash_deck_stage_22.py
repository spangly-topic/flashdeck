# === Stage 22: Месячный отчёт ===
# Project: FlashDeck
from collections import defaultdict
from datetime import datetime, timedelta


def format_month(month, year):
    return f"{month} {year}"


def parse_month(month, year):
    return datetime(year, month, 1)


def days_in_month(month, year):
    if month == 12:
        next_month = datetime(year + 1, 1, 1)
    else:
        next_month = datetime(year, month + 1, 1)
    return (next_month - timedelta(days=1)).day


def build_month_range(month, year):
    start = datetime(year, month, 1)
    end = start + timedelta(days=days_in_month(month, year) - 1)
    return start, end


def group_by_deck(learning, month_start, month_end):
    deck_counts = defaultdict(int)
    for entry in learning:
        if month_start <= entry["date"] <= month_end:
            deck_counts[entry["deck"]] += 1
    return dict(deck_counts)


def count_reviews(learning, month_start, month_end):
    return sum(1 for entry in learning if month_start <= entry["date"] <= month_end)


def compute_monthly_report(learning, month, year):
    month_start, month_end = build_month_range(month, year)
    next_month = month if month == 12 else month + 1
    next_year = year if month == 12 else year
    prev_month_start, prev_month_end = build_month_range(next_month, next_year)

    reviews = count_reviews(learning, month_start, month_end)
    prev_reviews = count_reviews(learning, prev_month_start, prev_month_end)

    if prev_reviews > 0:
        growth = (reviews - prev_reviews) / prev_reviews * 100
    else:
        growth = reviews if reviews > 0 else 0.0

    total_cards = reviews
    active_decks = len(group_by_deck(learning, month_start, month_end))
    days = days_in_month(month, year)

    return {
        "month": format_month(month, year),
        "reviews": reviews,
        "active_decks": active_decks,
        "days": days,
        "avg_per_day": round(reviews / days, 2) if days else 0,
        "prev_month": format_month(next_month, next_year),
        "prev_reviews": prev_reviews,
        "review_change": round(growth, 1),
        "up": reviews >= prev_reviews,
    }


def format_monthly_report(report):
    lines = [
        f"Month: {report['month']}",
        f"Reviews: {report['reviews']}",
        f"Active decks: {report['active_decks']}",
        f"Average per day: {report['avg_per_day']}",
        f"Previous month ({report['prev_month']}): {report['prev_reviews']}",
        f"Change: {report['review_change']}%",
        f"Trend: {'up' if report['up'] else 'down'}",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"question": "What is 2+2?", "answer": "4", "deck": "Math", "date": datetime(2024, 1, 5)},
        {"question": "Capital of France?", "answer": "Paris", "deck": "Geography", "date": datetime(2024, 1, 10)},
        {"question": "What is the sky color?", "answer": "Blue", "deck": "Science", "date": datetime(2024, 1, 15)},
        {"question": "What is 3+3?", "answer": "6", "deck": "Math", "date": datetime(2024, 2, 3)},
        {"question": "Capital of Italy?", "answer": "Rome", "deck": "Geography", "date": datetime(2024, 2, 8)},
        {"question": "What is the water color?", "answer": "Clear", "deck": "Science", "date": datetime(2024, 2, 12)},
        {"question": "What is 4+4?", "answer": "8", "deck": "Math", "date": datetime(2024, 2, 20)},
        {"question": "Capital of Spain?", "answer": "Madrid", "deck": "Geography", "date": datetime(2024, 2, 25)},
        {"question": "What is the air color?", "answer": "Colorless", "deck": "Science", "date": datetime(2024, 2, 28)},
    ]

    report = compute_monthly_report(sample, 1, 2024)
    print(format_monthly_report(report))
