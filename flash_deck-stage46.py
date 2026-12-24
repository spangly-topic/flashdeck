# === Stage 46: Настройки приложения ===
# Project: FlashDeck
DEFAULT_SETTINGS = {
    "language": "en",
    "default_interval_days": 7,
    "easy_interval_factor": 1.3,
    "hard_interval_factor": 0.7,
    "again_min_days": 1,
    "max_deck_size": 1000,
    "daily_review_limit": 0,
    "theme": "light",
    "sound_enabled": True,
}

VALID_LANGUAGES = {"en", "ru", "de", "es", "fr"}
VALID_THEMES = {"light", "dark", "system"}

def normalize_interval(value):
    try:
        interval = float(value)
    except (TypeError, ValueError):
        return None
    if interval <= 0:
        return None
    return int(round(interval))

def normalize_deck_size(value):
    try:
        size = int(value)
    except (TypeError, ValueError):
        return None
    if size <= 0:
        return None
    return size

def normalize_daily_limit(value):
    try:
        limit = int(value)
    except (TypeError, ValueError):
        return None
    if limit < 0:
        return None
    return limit

def validate_setting(key, value):
    if key == "language":
        return value in VALID_LANGUAGES
    if key == "theme":
        return value in VALID_THEMES
    if key == "default_interval_days":
        return normalize_interval(value) is not None
    if key == "again_min_days":
        return normalize_interval(value) is not None
    if key == "max_deck_size":
        return normalize_deck_size(value) is not None
    if key == "daily_review_limit":
        return normalize_daily_limit(value) is not None
    if key in ("easy_interval_factor", "hard_interval_factor"):
        try:
            factor = float(value)
        except (TypeError, ValueError):
            return False
        return factor > 0
    if key in ("sound_enabled",):
        return isinstance(value, bool)
    return False

def merge_settings(partial_settings):
    if not isinstance(partial_settings, dict):
        return dict(DEFAULT_SETTINGS)
    validated = {}
    for key, value in partial_settings.items():
        if key in DEFAULT_SETTINGS and validate_setting(key, value):
            validated[key] = value
    return {**DEFAULT_SETTINGS, **validated}
