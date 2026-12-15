# === Stage 37: Сохранение в файл ===
# Project: FlashDeck
import json
import os
import tempfile


def atomic_write_json(path, data):
    """Write 'data' as JSON to 'path' using a temporary file and atomic rename.

    The write happens in the same directory as 'path' so the rename stays on
    the same filesystem. If anything fails, the original file (if present) is
    left untouched and no partial file is visible at the target location.
    """
    directory = os.path.dirname(os.path.abspath(path)) or "."
    file_stem = os.path.basename(path)
    file_suffix = os.path.splitext(file_stem)[1]

    fd, temp_path = tempfile.mkstemp(
        prefix=file_stem + ".", suffix=file_suffix, dir=directory
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as temp_file:
            json.dump(data, temp_file, ensure_ascii=False, indent=2)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        os.replace(temp_path, path)
    except BaseException:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def load_json(path, default=None):
    """Load JSON from 'path'; return 'default' if the file is missing or invalid."""
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as source:
            return json.load(source)
    except (json.JSONDecodeError, OSError):
        return default
