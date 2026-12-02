# === Stage 16: Слияние записей ===
# Project: FlashDeck
def merge_records(source, target, field_names):
    merged = dict(target)
    for field in field_names:
        if field in source and source[field] not in (None, "", []):
            merged[field] = source[field]
    merged["_source_id"] = source.get("_id")
    merged["_target_id"] = target.get("_id")
    return merged


def merge_records_with_winner(source, target, field_names, winner):
    if winner == "source":
        merged = dict(source)
    elif winner == "target":
        merged = dict(target)
    else:
        raise ValueError("winner must be 'source' or 'target'")
    for field in field_names:
        if field in source and source[field] not in (None, "", []):
            merged[field] = source[field]
        elif field in target and target[field] not in (None, "", []):
            merged[field] = target[field]
    merged["_source_id"] = source.get("_id")
    merged["_target_id"] = target.get("_id")
    return merged


def combine_deck_cards(deck_a, deck_b):
    combined = dict(deck_a)
    combined["cards"] = list(deck_a.get("cards", [])) + list(deck_b.get("cards", []))
    combined["due_count"] = _count_due(combined.get("cards", []))
    return combined


def _count_due(cards):
    due = 0
    for card in cards:
        due += 1 if card.get("due") is None or card["due"] <= _today() else 0
    return due


def _today():
    from datetime import date
    return date.today()
