# === Stage 33: Экспорт в JSON ===
# Project: FlashDeck
import json
import datetime


def build_card_payload(card):
    """Return a plain dictionary representation of a card."""
    return {
        "question": card["question"],
        "answer": card["answer"],
        "deck_id": card["deck_id"],
        "created_at": card["created_at"].isoformat() if card["created_at"] else None,
    }


def serialize_cards(cards):
    """Serialize a list of cards to a JSON string with sorted keys and indentation."""
    payload = [build_card_payload(card) for card in cards]
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)


def serialize_revisions(revisions):
    """Serialize a list of revisions to a JSON string with sorted keys and indentation."""
    payload = [
        {
            "card_id": revision["card_id"],
            "interval_days": revision["interval_days"],
            "due_at": revision["due_at"].isoformat() if revision["due_at"] else None,
            "next_review_at": revision["next_review_at"].isoformat()
            if revision["next_review_at"]
            else None,
        }
        for revision in revisions
    ]
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)


def export_deck(deck):
    """Export a full deck (cards plus revisions) into a single JSON string."""
    cards = deck["cards"]
    revisions = deck["revisions"]
    payload = {
        "deck_id": deck["deck_id"],
        "name": deck["name"],
        "cards": serialize_cards(cards),
        "revisions": serialize_revisions(revisions),
    }
    return json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False)


if __name__ == "__main__":
    sample_deck = {
        "deck_id": "deck_001",
        "name": "Python Basics",
        "cards": [
            {
                "question": "What is a list?",
                "answer": "An ordered, mutable collection.",
                "deck_id": "deck_001",
                "created_at": datetime.date(2024, 1, 15),
            },
            {
                "question": "What does 'isinstance' check?",
                "answer": "The type of an object.",
                "deck_id": "deck_001",
                "created_at": datetime.date(2024, 1, 16),
            },
        ],
        "revisions": [
            {
                "card_id": "card_a",
                "interval_days": 1,
                "due_at": datetime.date(2024, 1, 20),
                "next_review_at": datetime.date(2024, 1, 25),
            },
        ],
    }
    print(export_deck(sample_deck))
