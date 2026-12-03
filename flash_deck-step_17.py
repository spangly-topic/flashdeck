# === Stage 17: Массовое обновление ===
# Project: FlashDeck
def preview_card_updates(cards, condition, changes):
    """
    Preview bulk updates for selected cards matching a condition.

    Args:
        cards: iterable of card-like objects with fields question, answer, deck, date.
        condition: callable(card) -> bool, returns True if the card should be updated.
        changes: dict mapping field name to new value to apply.

    Returns:
        list of dicts, each describing one card and the changes that would be applied.
    """
    previews = []
    for card in cards:
        if not condition(card):
            continue
        preview = {
            "question": card.question,
            "deck": card.deck,
            "changes": _format_changes(card, changes),
        }
        previews.append(preview)
    return previews


def _format_changes(card, changes):
    """
    Build a human-readable list of changes for a card.

    Returns:
        list of strings, each like "answer: old -> new".
    """
    formatted = []
    for field, new_value in changes.items():
        old_value = getattr(card, field, None)
        if old_value == new_value:
            continue
        arrow = " -> " if old_value is not None else " <- "
        formatted.append(f"{field}: {old_value}{arrow}{new_value}")
    return formatted


def apply_card_updates(cards, condition, changes):
    """
    Apply bulk updates to all selected cards matching the condition.

    Args:
        cards: iterable of card-like objects with fields question, answer, deck, date.
        condition: callable(card) -> bool, returns True if the card should be updated.
        changes: dict mapping field name to new value to apply.

    Returns:
        int, the number of cards that were updated.
    """
    updated_count = 0
    for card in cards:
        if condition(card):
            for field, new_value in changes.items():
                setattr(card, field, new_value)
            updated_count += 1
    return updated_count


def build_update_condition(field, old_value, new_value):
    """
    Build a condition that selects cards where a field changed from old to new.

    Args:
        field: name of the field to compare, e.g. "due_date".
        old_value: previous value that should no longer be present.
        new_value: new value that should now be present.

    Returns:
        callable(card) -> bool, True if the card matches the update criteria.
    """
    def _matches(card):
        current = getattr(card, field, None)
        return current == new_value and card.question is not None
    return _matches


if __name__ == "__main__":
    class MockCard:
        def __init__(self, question, answer, deck, date):
            self.question = question
            self.answer = answer
            self.deck = deck
            self.date = date

    sample_cards = [
        MockCard("Capital of France", "Paris", "Geography", "2024-01-01"),
        MockCard("Capital of Italy", "Rome", "Geography", "2024-01-02"),
        MockCard("Capital of Spain", "Madrid", "Geography", "2024-01-03"),
    ]

    changes = {"answer": "Updated Answer"}
    condition = lambda card: card.deck == "Geography"

    previews = preview_card_updates(sample_cards, condition, changes)
    print(f"Found {len(previews)} cards matching the condition.")
    for preview in previews:
        print(f"Card: {preview['question']}")
        print(f"Changes: {', '.join(preview['changes'])}")

    updated = apply_card_updates(sample_cards, condition, changes)
    print(f"Updated {updated} cards.")
