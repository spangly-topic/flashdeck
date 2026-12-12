# === Stage 30: Взвешенный рейтинг ===
# Project: FlashDeck
def default_weights():
    """Return the default scoring weights as a dict."""
    return {
        "difficulty": 0.5,
        "consecutiveness": 0.3,
        "streak": 0.2,
    }


def normalize_weights(weights, total=1.0):
    """Return a normalized weights dict summing to `total`."""
    if not weights:
        return {}
    raw_total = sum(weights.values())
    if raw_total <= 0:
        raise ValueError("weights must sum to a positive number")
    scaled = {key: (value / raw_total) * total for key, value in weights.items()}
    return scaled


def score_card(card, weights=None):
    """Compute a weighted score for a card.

    Returns a tuple (score, breakdown) where score is a float and breakdown
    is a dict mapping each metric name to its individual contribution.
    """
    weights = weights or default_weights()
    weights = normalize_weights(weights)

    metrics = {
        "difficulty": _difficulty_metric(card),
        "consecutiveness": _consecutiveness_metric(card),
        "streak": _streak_metric(card),
    }

    breakdown = {}
    score = 0.0
    for metric, weight in weights.items():
        value = metrics.get(metric, 0.0)
        contribution = value * weight
        breakdown[metric] = contribution
        score += contribution

    return score, breakdown


def _difficulty_metric(card):
    """Map a difficulty grade to a numeric value in [0, 1].

    Grades: Again=0.0, Hard=0.33, Good=0.66, Easy=1.0.
    """
    grade = card.get("difficulty")
    mapping = {
        "again": 0.0,
        "hard": 0.33,
        "good": 0.66,
        "easy": 1.0,
    }
    return mapping.get(str(grade).lower(), 0.0)


def _consecutiveness_metric(card):
    """Map consecutive review count to a value in [0, 1].

    Uses a saturating curve: 1 step -> 0.25, 3 -> 0.6, 5 -> 0.85, 8 -> 1.0.
    """
    consecutive = int(card.get("consecutive", 0) or 0)
    if consecutive <= 0:
        return 0.0
    return min(1.0, consecutive / 8.0)


def _streak_metric(card):
    """Map a review streak to a value in [0, 1].

    Uses a logarithmic growth so long streaks keep adding value without
    saturating too quickly.
    """
    streak = int(card.get("streak", 0) or 0)
    if streak <= 0:
        return 0.0
    return min(1.0, 1.0 - (1.0 / streak))
