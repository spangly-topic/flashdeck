# === Stage 54: Подсказки команд ===
# Project: FlashDeck
import difflib


def find_typo_suggestions(candidate, known_commands, max_suggestions=3):
    """Return a list of likely intended commands for a mistyped command.

    Args:
        candidate: the possibly mistyped command name.
        known_commands: iterable of correctly spelled command names.
        max_suggestions: maximum number of suggestions to return.

    Returns:
        A list of suggested command names, ordered by similarity.
        An empty list is returned when no meaningful suggestion exists.
    """
    if not candidate or not known_commands:
        return []

    known_set = set(known_commands)
    if candidate in known_set:
        return [candidate]

    suggestions = difflib.get_close_matches(
        candidate,
        known_set,
        n=max_suggestions,
        cutoff=0.4,
    )
    return suggestions


def format_typo_hint(candidate, suggestions):
    """Build a human-readable hint for a mistyped command.

    Args:
        candidate: the mistyped command name.
        suggestions: list of suggested command names.

    Returns:
        A formatted hint string, or an empty string when no suggestions exist.
    """
    if not suggestions:
        return ""

    joined = ", ".join(f'"{s}"' for s in suggestions)
    return f"Did you mean: {joined}?"


def suggest_command(command, known_commands):
    """Look up a command, returning it or a helpful typo hint.

    Args:
        command: the command name entered by the user.
        known_commands: iterable of valid command names.

    Returns:
        The command unchanged if it is valid. Otherwise returns a typo hint
        string. An empty string is returned for invalid or empty input.
    """
    command = command.strip()
    if not command:
        return ""

    if command in known_commands:
        return command

    suggestions = find_typo_suggestions(command, known_commands)
    return format_typo_hint(command, suggestions)
