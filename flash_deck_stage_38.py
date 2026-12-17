# === Stage 38: Загрузка из файла ===
# Project: FlashDeck
import json


class CorruptStateError(Exception):
    """Raised when the state file cannot be parsed as JSON."""


def load_state(path):
    """Load the application state from a JSON file.

    Returns the parsed state dictionary. Raises FileNotFoundError if the
    file does not exist and CorruptStateError if it contains invalid JSON.
    """
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        raise
    except (ValueError, OSError) as exc:
        raise CorruptStateError(str(exc)) from exc

    if not isinstance(data, dict):
        raise CorruptStateError("Top-level JSON value is not an object.")

    return data


def dump_state(state, path):
    """Write the application state to a JSON file.

    The data is serialized with two-space indentation and a trailing
    newline for readability. Raises CorruptStateError on failure.
    """
    try:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    except OSError as exc:
        raise CorruptStateError(str(exc)) from exc
