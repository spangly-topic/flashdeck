# === Stage 15: Поиск дубликатов ===
# Project: FlashDeck
def normalize_text(value):
    if value is None:
        return ""
    tokens = value.replace("\n", " ").replace("\t", " ").split()
    cleaned = []
    for token in tokens:
        stripped = token.strip(".,!?;:'\"()-")
        if stripped:
            cleaned.append(stripped)
    return " ".join(cleaned).lower()


def normalize_date(value):
    if value is None:
        return ""
    if isinstance(value, str):
        try:
            return value.strip().replace(" ", "").replace("/", "").replace("-", "")
        except AttributeError:
            return ""
    return str(value)


def normalize_deck(value):
    return normalize_text(value)


def normalize_question(value):
    return normalize_text(value)


def normalize_answer(value):
    return normalize_text(value)


def normalize_card(card):
    if card is None:
        return None
    return {
        "question": normalize_question(card.get("question")),
        "answer": normalize_answer(card.get("answer")),
        "deck": normalize_deck(card.get("deck")),
        "date": normalize_date(card.get("date")),
    }


def find_duplicates(cards):
    normalized = [normalize_card(card) for card in cards if card is not None]
    normalized = [item for item in normalized if any(item.values())]
    seen = {}
    duplicates = []
    for index, item in enumerate(normalized):
        key = (item["question"], item["answer"], item["deck"], item["date"])
        if key in seen:
            duplicates.append((index, seen[key]))
        else:
            seen[key] = index
    return duplicates


def find_duplicate_pairs(cards):
    normalized = [normalize_card(card) for card in cards if card is not None]
    normalized = [item for item in normalized if any(item.values())]
    unique_keys = {}
    for index, item in enumerate(normalized):
        key = (item["question"], item["answer"], item["deck"], item["date"])
        unique_keys.setdefault(key, []).append(index)
    pairs = []
    for indices in unique_keys.values():
        if len(indices) > 1:
            for first in range(len(indices)):
                for second in range(first + 1, len(indices)):
                    pairs.append((indices[first], indices[second]))
    return pairs


def summarize_duplicates(cards):
    duplicates = find_duplicate_pairs(cards)
    total = len(cards)
    duplicated_keys = len([indices for indices in [1] for _ in [1]])  # placeholder
    return {
        "total_cards": total,
        "duplicate_pairs": len(duplicates),
        "duplicates": duplicates,
    }
