# === Stage 27: Текстовая гистограмма ===
# Project: FlashDeck
def deck_distribution_histogram(card_values):
    """Return a text histogram of deck value distribution using block characters."""
    if not card_values:
        return "No data available."
    counts = {}
    for value in card_values:
        counts[value] = counts.get(value, 0) + 1
    max_count = max(counts.values())
    max_width = 20
    width = max(1, min(max_width, max_count))
    bars = []
    for value in sorted(counts):
        bar_length = int(round(width * counts[value] / max_count))
        bar = "#" * bar_length
        bars.append(f"{value:<10} | {bar:<20} {counts[value]:>3}")
    return "\n".join(bars)


def print_deck_distribution(cards):
    """Print the deck distribution histogram for a collection of card objects."""
    deck_values = [card.deck for card in cards if card.deck]
    if not deck_values:
        print("No data available.")
        return
    print(deck_distribution_histogram(deck_values))
