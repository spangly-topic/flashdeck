# === Stage 26: Интервальное повторение ===
# Project: FlashDeck
import datetime


class ReviewAnswer:
    """User response to a single due repetition."""

    def __init__(self, quality, correct):
        self.quality = quality
        self.correct = correct

    def __eq__(self, other):
        return isinstance(other, ReviewAnswer) and self.quality == other.quality and self.correct == other.correct


class Card:
    """A memorization card belonging to a deck."""

    def __init__(self, question, answer, deck, created_at=None):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.created_at = created_at or datetime.datetime.now()
        self.repetitions = []
        self.next_review_at = None
        self.interval_days = 0

    def record_answer(self, review_answer):
        self.repetitions.append(review_answer)


def _interval_for_quality(quality):
    """Return interval in days for a given quality rating (1..5)."""
    if quality < 1:
        raise ValueError("quality must be at least 1")
    if quality > 5:
        raise ValueError("quality must be at most 5")
    if quality <= 3:
        return 1
    if quality == 4:
        return 3
    if quality == 5:
        return 4
    return 7


def next_review_interval(card):
    """Compute the next review interval (days) from the last answer."""
    if not card.repetitions:
        return 0
    last = card.repetitions[-1]
    if not last.correct:
        return 1
    return _interval_for_quality(last.quality)


def next_due_date(card, today=None):
    """Return the next due date as a datetime for a card."""
    if card.next_review_at is not None:
        return card.next_review_at
    base = today or datetime.datetime.now()
    return base + datetime.timedelta(days=card.interval_days)


def schedule_repetition(card, review_answer, today=None):
    """Apply an answer to a card and set its next due date."""
    card.record_answer(review_answer)
    card.interval_days = next_review_interval(card)
    card.next_review_at = next_due_date(card, today)
    return card.interval_days


if __name__ == "__main__":
    deck_name = "Spanish"
    new_card = Card("hola", "hello", deck_name)
    schedule_repetition(new_card, ReviewAnswer(quality=4, correct=True))
    print("interval:", new_card.interval_days)
    print("next due:", next_due_date(new_card))
    schedule_repetition(new_card, ReviewAnswer(quality=5, correct=True))
    print("interval:", new_card.interval_days)
    print("next due:", next_due_date(new_card))
