# === Stage 18: Избранное ===
# Project: FlashDeck
import datetime


class Card:
    def __init__(self, question, answer, deck, created_at=None):
        self.id = None
        self.question = question
        self.answer = answer
        self.deck = deck
        self.created_at = created_at or datetime.datetime.now()
        self.starred = False

    def star(self):
        self.starred = True

    def unstar(self):
        self.starred = False

    def is_starred(self):
        return self.starred

    def to_dict(self):
        return {
            "id": self.id,
            "question": self.question,
            "answer": self.answer,
            "deck": self.deck,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "starred": self.starred,
        }

    @classmethod
    def from_dict(cls, data):
        card = cls(
            question=data.get("question"),
            answer=data.get("answer"),
            deck=data.get("deck"),
            created_at=datetime.datetime.fromisoformat(data["created_at"])
            if data.get("created_at")
            else None,
        )
        card.id = data.get("id")
        card.starred = data.get("starred", False)
        return card

    def __repr__(self):
        return f"Card(id={self.id}, starred={self.starred})"
