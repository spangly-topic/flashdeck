# === Stage 45: Цветной вывод ===
# Project: FlashDeck
import os

_ANSI_DISABLE = os.environ.get("NO_COLOR", "").strip().lower() in {"1", "true", "yes"}

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"
BG_BLACK = "\033[40m"


def colorize(text, color):
    """Wrap text in ANSI escape codes unless colors are disabled."""
    if _ANSI_DISABLE:
        return text
    return f"{color}{text}{RESET}"


def header(text, width=60):
    """Print a colored centered banner line."""
    if _ANSI_DISABLE:
        return print(text)
    padding = (width - len(text)) // 2
    return print(colorize(" " * padding + text + " " * padding, BOLD + CYAN))


def section(text):
    """Print a colored section divider."""
    if _ANSI_DISABLE:
        print("-" * 60)
        return
    return print(colorize(text, WHITE) + BG_BLACK + RESET)


def success(message):
    print(colorize("  " + message, GREEN))


def info(message):
    print(colorize(message, CYAN))


def warning(message):
    print(colorize(message, YELLOW))


def error(message):
    print(colorize("  ERROR: " + message, RED + BOLD))


def dim(message):
    print(colorize("  " + message, DIM))


def stat_card(title, value, color):
    """Render a small colored status block."""
    if _ANSI_DISABLE:
        print(f"{title}: {value}")
        return
    print(colorize(f"  {title}", color) + colorize(f"\n  {value}", color))


def progress(done, total, color=GREEN):
    """Print a simple colored progress line."""
    if _ANSI_DISABLE:
        print(f"[{done}/{total}]")
        return
    filled = int(round(done / total * 40)) if total else 0
    bar = colorize("#" * filled, color) + colorize("-" * (40 - filled), DIM)
    print(f"[{bar}] {done}/{total}")
