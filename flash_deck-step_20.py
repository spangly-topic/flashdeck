# === Stage 20: Общая сводка ===
# Project: FlashDeck
from collections import Counter


def summarize_deck(cards):
    """Return a summary dict over a list of flashcard records.

    Each card is expected to have ``question``, ``answer`` and ``deck``
    fields, where ``answer`` is one of the interval keywords:
    ``again``, ``hard``, ``good`` or ``easy``.
    """
    total = len(cards)

    by_answer = Counter()
    for card in cards:
        answer = card.get("answer", "unknown")
        by_answer[answer] += 1

    by_deck = Counter(card.get("deck", "unknown") for card in cards)

    fresh = [card for card in cards if card.get("date")]
    recent = sorted(fresh, key=lambda c: c["date"], reverse=True)

    return {
        "total": total,
        "by_answer": dict(by_answer),
        "by_deck": dict(by_deck),
        "recent": recent[:20],
    }
