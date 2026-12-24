# === Stage 47: Настройки из окружения ===
# Project: FlashDeck
import os
from typing import Any


PROJECT_PREFIX = "FLASHDECK"


def _prefix_key(name: str) -> str:
    return f"{PROJECT_PREFIX}_{name.upper()}"


def get_env(name: str, default: Any = None) -> Any:
    return os.environ.get(_prefix_key(name), default)


def get_bool_env(name: str, default: bool = False) -> bool:
    raw = os.environ.get(_prefix_key(name))
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on", "y"}


def get_int_env(name: str, default: int = 0) -> int:
    raw = os.environ.get(_prefix_key(name))
    if raw is None:
        return default
    try:
        return int(raw.strip())
    except ValueError:
        return default


def get_float_env(name: str, default: float = 0.0) -> float:
    raw = os.environ.get(_prefix_key(name))
    if raw is None:
        return default
    try:
        return float(raw.strip())
    except ValueError:
        return default


def get_str_env(name: str, default: str = "") -> str:
    return os.environ.get(_prefix_key(name), default)


def load_settings() -> dict:
    settings: dict[str, Any] = {}

    settings["enable_stats"] = get_bool_env("enable_stats", True)
    settings["enable_export"] = get_bool_env("enable_export", True)
    settings["max_deck_size"] = get_int_env("max_deck_size", 1000)
    settings["default_interval_days"] = get_int_env("default_interval_days", 7)
    settings["min_streak_days"] = get_int_env("min_streak_days", 1)
    settings["repeat_factor"] = get_float_env("repeat_factor", 2.5)
    settings["log_level"] = get_str_env("log_level", "INFO")
    settings["data_dir"] = get_str_env("data_dir", "")
    settings["project_name"] = get_str_env("project_name", "FlashDeck")

    return settings
