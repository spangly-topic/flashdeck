# === Stage 50: Буфер журнала ===
# Project: FlashDeck
import time
from collections import deque


class RingLog:
    """Bounded in-memory buffer of recent journal messages."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._messages = deque(maxlen=capacity)
        self._sequence = 0

    def log(self, message):
        """Append a message, keeping only the most recent `capacity` entries."""
        self._sequence += 1
        self._messages.append((self._sequence, message))

    def get_message(self, message_id):
        """Return a message by its sequence id or None if not present."""
        for seq, message in self._messages:
            if seq == message_id:
                return message
        return None

    def get_message_at(self, index):
        """Return the message at zero-based index or None if out of range."""
        if index < 0 or index >= len(self._messages):
            return None
        return self._messages[index][1]

    def get_next_message_id(self):
        """Return the id that the next appended message will receive."""
        return self._sequence + 1

    def get_all_messages(self):
        """Return a list of (id, message) tuples in chronological order."""
        return list(self._messages)

    def clear(self):
        """Empty the buffer while preserving the sequence counter."""
        self._messages.clear()

    def __len__(self):
        return len(self._messages)

    def __contains__(self, message_id):
        return self.get_message(message_id) is not None
