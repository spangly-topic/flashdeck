# === Stage 44: Карточка записи ===
# Project: FlashDeck
from datetime import datetime

class Card:
    def __init__(self, question, answer, deck_id, created_at=None):
        self.question = question
        self.answer = answer
        self.deck_id = deck_id
        self.created_at = created_at or datetime.utcnow().isoformat()

    def to_dict(self):
        return {
            "question": self.question,
            "answer": self.answer,
            "deck_id": self.deck_id,
            "created_at": self.created_at,
            "reviews": [],
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            question=data.get("question"),
            answer=data.get("answer"),
            deck_id=data.get("deck_id"),
            created_at=data.get("created_at"),
        )


class Review:
    def __init__(self, card_id, due_at, interval_days, ease_factor):
        self.card_id = card_id
        self.due_at = due_at
        self.interval_days = interval_days
        self.ease_factor = ease_factor

    def to_dict(self):
        return {
            "card_id": self.card_id,
            "due_at": self.due_at,
            "interval_days": self.interval_days,
            "ease_factor": self.ease_factor,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            card_id=data.get("card_id"),
            due_at=data.get("due_at"),
            interval_days=data.get("interval_days"),
            ease_factor=data.get("ease_factor"),
        )


def build_sample_card():
    return Card(
        question="What is the capital of France?",
        answer="Paris",
        deck_id="geography",
        created_at="2024-01-15T09:30:00",
    )
