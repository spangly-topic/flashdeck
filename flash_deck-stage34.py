# === Stage 34: Импорт из JSON ===
# Project: FlashDeck
import json
from datetime import datetime


def _parse_date(value):
    if not isinstance(value, str):
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y/%m/%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def import_from_json(json_string, card_fields=("question", "answer")):
    accepted = []
    rejected = []

    try:
        raw = json.loads(json_string)
    except json.JSONDecodeError as error:
        return accepted, [
            {"index": None, "reason": "invalid json", "detail": str(error)}
        ]

    entries = raw if isinstance(raw, list) else [raw]

    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            rejected.append(
                {"index": index, "reason": "not an object", "detail": type(entry).__name__}
            )
            continue

        question = entry.get("question")
        answer = entry.get("answer")
        deck = entry.get("deck")
        date_value = entry.get("date")

        if question is None or answer is None:
            rejected.append(
                {
                    "index": index,
                    "reason": "missing required field",
                    "detail": "question and answer must both be present",
                }
            )
            continue

        if deck is None:
            deck = "default"

        card_date = _parse_date(date_value) if date_value is not None else None
        if card_date is None:
            rejected.append(
                {
                    "index": index,
                    "reason": "invalid date",
                    "detail": f"value: {date_value!r}",
                }
            )
            continue

        accepted.append(
            {
                "id": index,
                "question": question,
                "answer": answer,
                "deck": deck,
                "date": card_date.isoformat(),
            }
        )

    return accepted, rejected
