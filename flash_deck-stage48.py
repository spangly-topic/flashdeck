# === Stage 48: Очередь на сегодня ===
# Project: FlashDeck
from datetime import datetime
from typing import List, Dict


class Card:
    def __init__(self, question, answer, deck, date):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.date = date


class Repetition:
    def __init__(self, card, interval, due_date, next_interval):
        self.card = card
        self.interval = interval
        self.due_date = due_date
        self.next_interval = next_interval


def build_today_queue(cards: List[Card],
                      repetitions: List[Repetition],
                      max_new: int) -> List[Dict]:
    """Build the queue of cards to review today with a limit on new cards.

    New cards are limited by ``max_new``. Reviewed cards (those with a
    repetition due today) are included without any limit.
    """
    today = datetime.now().date()
    new_cards = [c for c in cards if c.date == today]
    reviewed = [r for r in repetitions if r.due_date == today]

    queue = []
    for card in new_cards[:max_new]:
        queue.append({
            "type": "new",
            "card": card,
            "interval": 0,
        })

    for repetition in reviewed:
        queue.append({
            "type": "review",
            "card": repetition.card,
            "interval": repetition.next_interval,
        })

    return queue


if __name__ == "__main__":
    sample_cards = [
        Card("What is 2 + 2?", "4", "Math", "2024-05-20"),
        Card("Capital of France?", "Paris", "Geography", "2024-05-20"),
        Card("Python year?", "1991", "History", "2024-05-20"),
    ]

    sample_reps = [
        Repetition(sample_cards[0], 1, "2024-05-20", 3),
        Repetition(sample_cards[1], 2, "2024-05-20", 4),
    ]

    result = build_today_queue(sample_cards, sample_reps, max_new=2)
    for item in result:
        print(f"{item['type']} | {item['card'].question} "
              f"| interval={item['interval']}")
