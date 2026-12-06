# === Stage 21: Недельный отчёт ===
# Project: FlashDeck
def format_weekly_report(cards, reviews, week_start=None):
    """
    Build a weekly study report as a text table from flashcards and reviews.

    cards: iterable of card-like objects with question, answer, deck, date.
    reviews: iterable of review-like objects with card, interval, answered,
             date, correct (bool).
    week_start: optional datetime.date marking Monday of the report week.
    """
    from datetime import date, timedelta

    if week_start is None:
        week_start = date.today() - timedelta(days=date.today().weekday())

    today = date.today()
    if today < week_start:
        return "No reports in the past week."

    week_end = week_start + timedelta(days=6)
    week_reviews = [r for r in reviews if week_start <= r["date"] <= week_end]
    week_cards = [c for c in cards if week_start <= c["date"] <= week_end]

    deck_counts = {}
    for review in week_reviews:
        deck_counts[review["card"]["deck"]] = deck_counts.get(
            review["card"]["deck"], 0
        ) + 1

    total_reviews = len(week_reviews)
    correct_reviews = sum(1 for r in week_reviews if r["correct"])
    accuracy = (correct_reviews / total_reviews * 100.0) if total_reviews else 0.0

    total_cards = len(week_cards)
    total_days = (week_end - week_start).days + 1

    lines = []
    lines.append("FlashDeck Weekly Report")
    lines.append(f"Week of {week_start.isoformat()} to {week_end.isoformat()}")
    lines.append("")
    lines.append(f"Cards created: {total_cards:>4}")
    lines.append(f"Reviews done:  {total_reviews:>4}")
    lines.append(f"Accuracy:      {accuracy:>5.1f}%")
    lines.append("")
    lines.append("Reviews by deck:")
    lines.append("-" * 24)

    deck_lines = [f"{deck:<16} {count:>4}" for deck, count in deck_counts.items()]
    lines.extend(deck_lines)

    if not deck_lines:
        lines.append("  (none)")
    lines.append("")

    interval_lines = [
        f"{interval:>4}d  {count:>4}"
        for interval, count in sorted(
            deck_counts.items(), key=lambda kv: int(kv[0].replace("d", ""))
        )
        if interval.endswith("d")
    ]
    if interval_lines:
        lines.append("Reviews by interval:")
        lines.append("-" * 24)
        lines.extend(interval_lines)

    return "\n".join(lines)
