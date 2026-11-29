# === Stage 11: Теги ===
# Project: FlashDeck
import re
import datetime


class CardTagError(Exception):
    """Raised when a tag is invalid."""


def validate_tag(tag):
    """Return a normalized tag or raise CardTagError."""
    if not isinstance(tag, str) or not tag.strip():
        raise CardTagError("tag must be a non-empty string")
    normalized = re.sub(r"\s+", " ", tag.strip())
    normalized = re.sub(r"[^a-zA-Z0-9_\-\s]", "", normalized)
    if not normalized:
        raise CardTagError("tag contains only disallowed characters")
    return normalized


class Card:
    def __init__(self, question, answer, deck, created=None):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.created = created or datetime.datetime.now()
        self.tags = []

    def add_tag(self, tag):
        tag = validate_tag(tag)
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag):
        tag = validate_tag(tag)
        if tag in self.tags:
            self.tags.remove(tag)

    def has_tag(self, tag):
        return tag in self.tags

    def tags_with(self, tag):
        return [card for card in Card._all_cards if card.has_tag(tag)]

    def __repr__(self):
        return f"Card(question={self.question!r}, tags={self.tags!r})"


Card._all_cards = []


def register_card(card):
    Card._all_cards.append(card)


def unregister_card(card):
    if card in Card._all_cards:
        Card._all_cards.remove(card)
