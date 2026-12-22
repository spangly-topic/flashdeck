# === Stage 43: Табличный вывод ===
# Project: FlashDeck
def format_card_table(cards, max_width=60, truncate="..."):
    questions = [card["question"] for card in cards]
    answers = [card["answer"] for card in cards]
    decks = [card["deck"] for card in cards]
    dates = [card["date"] for card in cards]

    widths = {
        "question": max([len(d) for d in questions], default=0),
        "answer": max([len(d) for d in answers], default=0),
        "deck": max([len(d) for d in decks], default=0),
        "date": max([len(d) for d in dates], default=0),
    }

    for column in widths:
        if widths[column] > max_width:
            widths[column] = max_width

    def truncate_value(value, limit):
        if len(value) <= limit:
            return value
        return value[: limit - len(truncate)] + truncate

    header = " | ".join(
        column.capitalize() for column in widths.keys()
    )
    separator = "-+-".join("-" * widths[column] for column in widths.keys())

    lines = [header, separator]

    for card in cards:
        row = [
            truncate_value(card["question"], widths["question"]),
            truncate_value(card["answer"], widths["answer"]),
            truncate_value(card["deck"], widths["deck"]),
            truncate_value(card["date"], widths["date"]),
        ]
        lines.append(" | ".join(row))

    return "\n".join(lines)


def print_card_table(cards, max_width=60):
    print(format_card_table(cards, max_width=max_width))
