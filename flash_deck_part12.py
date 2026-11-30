# === Stage 12: Группировка ===
# Project: FlashDeck
from collections import defaultdict
from typing import Dict, List


def group_by_answer(cards: List[dict]) -> Dict[str, int]:
    """Group cards by their 'answer' field and count occurrences in each group."""
    counts: Dict[str, int] = defaultdict(int)
    for card in cards:
        answer = card.get("answer", "")
        counts[answer] += 1
    return dict(counts)


def group_by_answer_sorted(cards: List[dict]) -> List[tuple]:
    """Group cards by 'answer' and return groups sorted by descending count."""
    counts = group_by_answer(cards)
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)


def summarize_answer_groups(cards: List[dict]) -> dict:
    """Build a summary dict with per-answer counts and total card number."""
    counts = group_by_answer(cards)
    total = len(cards)
    summary = {
        "groups": counts,
        "total_cards": total,
        "group_count": len(counts),
    }
    return summary
