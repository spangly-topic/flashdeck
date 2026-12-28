# === Stage 55: Справка по командам ===
# Project: FlashDeck
HELP_COMMANDS = [
    ("add", "Add a new card to a deck", "add -d deck_name -f front -b back"),
    ("list", "List all decks", "list"),
    ("show", "Show details of a specific card", "show -d deck_name -f front"),
    ("review", "Review due cards with spaced repetition", "review"),
    ("stats", "Show learning statistics", "stats"),
    ("newdeck", "Create a new deck", "newdeck -n deck_name"),
    ("export", "Export a deck to a file", "export -d deck_name -o file.txt"),
    ("help", "Show this help message", "help"),
]

def show_help():
    """Print a help message with all commands and their examples."""
    print("FlashDeck - Spaced Repetition Flashcards")
    print("=" * 40)
    print("Available commands:")
    for command, description, example in HELP_COMMANDS:
        print(f"  {command:<12} - {description}")
        print(f"             Example: {example}")
    print("=" * 40)
    print("Type 'help' for this message, or 'quit' to exit.")
