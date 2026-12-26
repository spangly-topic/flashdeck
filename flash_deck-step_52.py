# === Stage 52: Интерактивное меню ===
# Project: FlashDeck
COMMANDS = {
    "new": cmd_new,
    "dup": cmd_dup,
    "del": cmd_del,
    "show": cmd_show,
    "edit": cmd_edit,
    "exit": exit_menu,
}

def cmd_new(deck, card_id):
    """Add a new card to a deck."""
    deck.append({
        "id": card_id,
        "question": "",
        "answer": "",
        "deck": deck_name,
        "created": today,
        "reviews": [],
    })
    print(f"Card #{card_id} created.")


def cmd_dup(deck, card_id):
    """Duplicate an existing card."""
    index = find_card(deck, card_id)
    if index is None:
        print(f"Card #{card_id} not found.")
        return
    new_id = card_id + 1
    deck.append(dict(deck[index]))
    deck[-1]["id"] = new_id
    print(f"Card #{new_id} duplicated.")


def cmd_del(deck, card_id):
    """Delete a card by id."""
    index = find_card(deck, card_id)
    if index is None:
        print(f"Card #{card_id} not found.")
        return
    removed = deck.pop(index)
    print(f"Card #{removed['id']} deleted.")


def cmd_show(deck, card_id):
    """Print details of a card."""
    index = find_card(deck, card_id)
    if index is None:
        print(f"Card #{card_id} not found.")
        return
    card = deck[index]
    print(f"ID: {card['id']}")
    print(f"Deck: {card['deck']}")
    print(f"Question: {card['question']}")
    print(f"Answer: {card['answer']}")
    print(f"Reviews: {len(card['reviews'])}")


def cmd_edit(deck, card_id):
    """Edit fields of a card interactively."""
    index = find_card(deck, card_id)
    if index is None:
        print(f"Card #{card_id} not found.")
        return
    card = deck[index]
    card["question"] = input("New question: ")
    card["answer"] = input("New answer: ")
    print(f"Card #{card['id']} updated.")


def find_card(deck, card_id):
    """Return the index of a card by id, or None."""
    for i, card in enumerate(deck):
        if card["id"] == card_id:
            return i
    return None


def exit_menu():
    """Exit the interactive command menu."""
    print("Goodbye.")
