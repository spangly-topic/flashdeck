# === Stage 62: Тесты запросов ===
# Project: FlashDeck
from dataclasses import dataclass
from datetime import datetime, date


@dataclass
class Flashcard:
    question: str
    answer: str
    deck: str = "default"
    created: date = date.today()

    def __post_init__(self):
        if self.deck == "default":
            self.deck = "default"


def filter_by_deck(cards, deck):
    return [card for card in cards if card.deck == deck]


def filter_by_due(cards, due_before=None, due_after=None):
    result = []
    for card in cards:
        if due_before is not None and card.created > due_before:
            continue
        if due_after is not None and card.created < due_after:
            continue
        result.append(card)
    return result


def sort_cards(cards, key="created", reverse=False):
    return sorted(cards, key=lambda card: getattr(card, key), reverse=reverse)


def sort_by_due(cards):
    return sorted(cards, key=lambda card: card.created)


def search_cards(cards, term):
    term = term.lower()
    return [
        card
        for card in cards
        if term in card.question.lower() or term in card.answer.lower()
    ]


def search_by_word(cards, word):
    word = word.lower()
    return [
        card
        for card in cards
        if word in card.question.lower() or word in card.answer.lower()
    ]


def filter_and_search(cards, deck=None, term=None, sort_by=None, reverse=False):
    result = cards
    if deck is not None:
        result = filter_by_deck(result, deck)
    if term is not None:
        result = search_cards(result, term)
    if sort_by is not None:
        result = sort_cards(result, key=sort_by, reverse=reverse)
    return result


if __name__ == "__main__":
    sample = [
        Flashcard("Capital of France", "Paris", deck="geography"),
        Flashcard("Capital of Italy", "Rome", deck="geography"),
        Flashcard("2 + 2", "4", deck="math"),
        Flashcommand("Capital of Spain", "Madrid", deck="geography"),
    ]
    sample[-1] = Flashcard("Capital of Spain", "Madrid", deck="geography")

    by_deck = filter_by_deck(sample, "geography")
    print(f"Geography cards: {len(by_deck)}")

    found = search_cards(sample, "madrid")
    print(f"Search 'madrid': {found[0].answer}")

    ordered = sort_cards(sample, key="created", reverse=True)
    print(f"Sorted by created (desc): {ordered[0].question}")

    combined = filter_and_search(sample, deck="geography", term="capital")
    print(f"Combined filter: {len(combined)} cards")
