# === Stage 29: Ключевые метрики ===
# Project: FlashDeck
import datetime


class DeckStats:
    def __init__(self, deck_name, cards):
        self.deck_name = deck_name
        self.cards = cards

    def total_cards(self):
        return len(self.cards)

    def due_cards(self):
        now = datetime.datetime.now()
        return sum(1 for c in self.cards if c.is_due(now))

    def new_cards(self):
        return sum(1 for c in self.cards if c.review is None)

    def cards_by_interval(self):
        counts = {}
        for c in self.cards:
            interval = c.interval
            counts[interval] = counts.get(interval, 0) + 1
        return sorted(counts.items())

    def retention_rate(self):
        total = self.total_cards()
        if total == 0:
            return 0.0
        reviewed = [c for c in self.cards if c.review is not None]
        return len(reviewed) / total * 100


def format_interval(interval):
    if interval == 0:
        return "today"
    if interval == 1:
        return "tomorrow"
    return f"{interval}d"


def print_deck_stats(stats):
    print("=" * 40)
    print(f"Deck: {stats.deck_name}")
    print("=" * 40)
    print(f"Total cards:  {stats.total_cards()}")
    print(f"Due now:      {stats.due_cards()}")
    print(f"New cards:    {stats.new_cards()}")
    print(f"Retention:    {stats.retention_rate():.1f}%")
    print("-" * 40)
    print("Cards by interval:")
    for interval, count in stats.cards_by_interval():
        print(f"  {format_interval(interval):<12} {count}")
    print("=" * 40)


def print_project_stats(cards):
    decks = {}
    for c in cards:
        decks[c.deck_name] = decks.get(c.deck_name, [])
        decks[c.deck_name].append(c)

    total = len(cards)
    due = sum(1 for c in cards if c.is_due(datetime.datetime.now()))
    new = sum(1 for c in cards if c.review is None)
    reviewed = [c for c in cards if c.review is not None]
    retention = (len(reviewed) / total * 100) if total else 0.0

    print("=" * 40)
    print("Project Statistics")
    print("=" * 40)
    print(f"Total cards:  {total}")
    print(f"Due now:      {due}")
    print(f"New cards:    {new}")
    print(f"Retention:    {retention:.1f}%")
    print("-" * 40)
    print("Cards by deck:")
    for name, deck_cards in sorted(decks.items()):
        print(f"  {name:<20} {len(deck_cards)}")
    print("=" * 40)
