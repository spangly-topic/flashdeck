# === Stage 28: Прогноз сроков ===
# Project: FlashDeck
import datetime


class Card:
    def __init__(self, question, answer, deck, due=None):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.created = due or datetime.date.today()
        self.last_reviewed = None
        self.interval = 0
        self.repetitions = 0

    def due_date(self):
        return self.created if self.interval == 0 else self.last_reviewed + datetime.timedelta(days=self.interval)


class Review:
    def __init__(self, card, quality, date=None):
        self.card = card
        self.quality = quality
        self.date = date or datetime.date.today()


def _next_interval(card, quality, settings):
    if card.repetitions == 0:
        if quality < settings["easy_threshold"]:
            return 1
        return settings["new_interval"]
    if quality < settings["easy_threshold"]:
        return max(1, card.interval // 2)
    if quality < settings["hard_threshold"]:
        return max(1, card.interval // 2)
    if quality < settings["good_threshold"]:
        return max(1, card.interval)
    return max(2, card.interval * settings["growth_factor"])


def _apply_quality(card, quality, settings):
    if quality >= settings["hard_threshold"]:
        card.interval = max(1, card.interval // 2)
        return
    if quality >= settings["good_threshold"]:
        card.interval = card.interval if card.repetitions == 0 else card.interval
        return
    if quality >= settings["easy_threshold"]:
        card.interval = card.interval * settings["growth_factor"]
        return
    card.interval = max(1, card.interval // 2)


def predict_due_dates(cards, settings=None):
    settings = settings or {
        "new_interval": 1,
        "growth_factor": 1,
        "good_threshold": 3,
        "hard_threshold": 4,
        "easy_threshold": 5,
    }
    predictions = []
    for card in cards:
        due = card.due_date()
        predictions.append({"card_id": id(card), "question": card.question, "due": due})
    return predictions


def apply_reviews(cards, reviews, settings=None):
    settings = settings or {
        "new_interval": 1,
        "growth_factor": 1,
        "good_threshold": 3,
        "hard_threshold": 4,
        "easy_threshold": 5,
    }
    for review in reviews:
        card = review.card
        card.last_reviewed = review.date
        card.repetitions += 1
        _apply_quality(card, review.quality, settings)
        card.interval = _next_interval(card, review.quality, settings)
        card.due_date()
    return cards
