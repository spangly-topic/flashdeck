# === Stage 35: Экспорт в CSV ===
# Project: FlashDeck
import csv
import io


def export_deck_to_csv(deck):
    """Serialize a deck into a CSV string with proper escaping.

    deck: dict mapping card_id -> Card object.
    Returns a str containing the CSV representation.
    """
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")

    writer.writerow(["id", "question", "answer", "deck_id", "created_at"])

    for card_id in sorted(deck):
        card = deck[card_id]
        writer.writerow([
            card.id,
            card.question,
            card.answer,
            card.deck_id,
            card.created_at,
        ])

    return buffer.getvalue()


def parse_csv_string(text):
    """Parse a CSV string produced by export_deck_to_csv.

    Returns a dict mapping card_id -> Card object.
    """
    reader = csv.DictReader(io.StringIO(text))
    deck = {}
    for row in reader:
        deck[row["id"]] = Card(
            id=row["id"],
            question=row["question"],
            answer=row["answer"],
            deck_id=row["deck_id"],
            created_at=row["created_at"],
        )
    return deck


class Card:
    def __init__(self, id, question, answer, deck_id, created_at):
        self.id = id
        self.question = question
        self.answer = answer
        self.deck_id = deck_id
        self.created_at = created_at
