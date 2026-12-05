# === Stage 19: Просмотр истории ===
# Project: FlashDeck
from datetime import datetime


def format_history_entry(card, repetition, compact_width=80):
    """Render a single card record as a compact, single-line history entry.

    card   -> object exposing question, answer, deck, created_at
    repetition -> object exposing last_review, interval, ease, repetitions, lapses
    """
    question = (card.question or "").strip()
    answer = (card.answer or "").strip()
    deck = (card.deck or "").strip()
    created = card.created_at or datetime.min
    last_review = repetition.last_review or created
    interval = repetition.interval or 0
    ease = repetition.ease or 0
    reps = repetition.repetitions or 0
    lapses = repetition.lapses or 0

    parts = []
    parts.append(f"{deck:<16}")
    parts.append(f"Q: {question[:28]}")
    parts.append(f"A: {answer[:28]}")
    parts.append(f"created={created:%Y-%m-%d}")
    parts.append(f"last={last_review:%Y-%m-%d}")
    parts.append(f"interval={interval}")
    parts.append(f"ease={ease}")
    parts.append(f"reps={reps}")
    parts.append(f"lapses={lapses}")

    body = " | ".join(parts)
    if len(body) > compact_width:
        body = body[:compact_width - 3] + "..."
    return body


def summarize_card(card, repetition):
    """Produce a short human-readable summary line for a card record."""
    question = (card.question or "").strip()
    deck = (card.deck or "").strip()
    interval = repetition.interval or 0
    reps = repetition.repetitions or 0
    lapses = repetition.lapses or 0
    state = "new"
    if reps >= 1 and interval > 0:
        state = f"learning" if interval < 21 else "review"
    return f"[{state}] {deck} :: {question[:40]}"


class CompactHistoryView:
    """Self-contained view that formats card records in compact history form."""

    def __init__(self, width=80):
        self.width = width

    def render(self, records):
        """records is an iterable of (card, repetition) tuples."""
        lines = []
        for card, repetition in records:
            lines.append(format_history_entry(card, repetition, self.width))
        return "\n".join(lines)

    def render_summary(self, records):
        """records is an iterable of (card, repetition) tuples."""
        lines = []
        for card, repetition in records:
            lines.append(summarize_card(card, repetition))
        return "\n".join(lines)
