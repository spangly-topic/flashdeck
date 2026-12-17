# === Stage 39: Ротация резервных копий ===
# Project: FlashDeck
"""FlashDeck backup module: rotate and keep only the last N data-file backups."""

import os
import shutil
from datetime import datetime

BACKUP_DIR = "backups"
MAX_BACKUPS = 5


def backup_path(filename):
    """Return the full path for a backup of the given filename."""
    return os.path.join(BACKUP_DIR, filename + ".bak")


def rotate_backups(filename):
    """Remove old backups so only the last MAX_BACKUPS remain.

    Backups are ordered by name; a higher timestamp means a newer backup.
    The newest one is kept, the rest are dropped from the oldest onward.
    """
    if not os.path.isdir(BACKUP_DIR):
        return

    candidates = [
        entry for entry in os.listdir(BACKUP_DIR)
        if entry.endswith(".bak")
    ]
    candidates.sort(key=_backup_sort_key)

    for old in candidates[:-MAX_BACKUPS]:
        old_path = os.path.join(BACKUP_DIR, old)
        if os.path.isfile(old_path):
            os.remove(old_path)


def make_backup(filename, destination=None):
    """Copy the data file into the backup directory.

    The copy is written with a timestamp suffix so backups stay
    distinguishable and can be ordered by age.
    """
    os.makedirs(BACKUP_DIR, exist_ok=True)

    source = filename if destination is None else destination
    if not os.path.isfile(source):
        raise FileNotFoundError(source)

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    target = os.path.join(BACKUP_DIR, f"{filename}.bak-{timestamp}")

    shutil.copyfile(source, target)
    return target


def _backup_sort_key(entry):
    """Sort key that ignores the timestamp so backups are ordered by name."""
    name = entry[:-4]
    return name.rsplit("-", 1)[0], name.rsplit("-", 1)[1]


def list_backups(filename):
    """Return the list of backup filenames for a data file, newest first."""
    if not os.path.isdir(BACKUP_DIR):
        return []

    candidates = [
        entry for entry in os.listdir(BACKUP_DIR)
        if entry.startswith(filename + ".bak")
    ]
    candidates.sort(key=_backup_sort_key, reverse=True)
    return candidates
