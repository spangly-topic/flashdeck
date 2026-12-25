# === Stage 49: Журнал действий ===
# Project: FlashDeck
import logging

_LOG_NAME = "flashdeck"
_LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
_LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def configure_logger(level=logging.INFO, name=_LOG_NAME):
    """Configure and return a module-level logger for FlashDeck.

    Creates a logger with the given level, attaches a StreamHandler
    with a human-readable format, and returns it. Safe to call
    multiple times; the handler is only added once.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    had_handlers = bool(logger.handlers)
    logger.handlers.clear()

    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(_LOG_FORMAT, _LOG_DATE_FORMAT))
    logger.addHandler(handler)

    logger.propagate = False
    if not had_handlers:
        logger.debug("FlashDeck logger configured at level %s", logging.getLevelName(level))

    return logger


def get_logger(level=logging.INFO, name=_LOG_NAME):
    """Return a configured logger, constructing it on first use."""
    if not logging.getLogger(name).hasHandlers():
        configure_logger(level=level, name=name)
    return logging.getLogger(name)


def log_deck_action(logger, action, deck_id, message):
    """Log a user-facing deck action at INFO level."""
    logger.info("action=%s deck=%s %s", action, deck_id, message)


def log_study_progress(logger, card_id, interval, days_until_due):
    """Log a study event, including the scheduled next review."""
    logger.info("review card=%s interval=%d days_until_due=%d",
                card_id, interval, days_until_due)


def log_error_context(logger, action, deck_id, error):
    """Log an error while performing a deck action at ERROR level."""
    logger.error("action=%s deck=%s failed: %s", action, deck_id, error)


if __name__ == "__main__":
    deck_logger = configure_logger(level=logging.DEBUG)
    deck_logger.info("Deck 'Vocabulary' created")
    deck_logger.debug("Debug trace: initializing scheduler")
    deck_logger.warning("Deck 'Math' exceeds daily limit")
    log_study_progress(deck_logger, card_id=42, interval=3, days_until_due=2)
