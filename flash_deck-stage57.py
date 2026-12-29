# === Stage 57: Отмена и повтор ===
# Project: FlashDeck
from collections import deque

OPERATION_STACK_LIMIT = 50


class OperationStack:
    def __init__(self):
        self._stack = deque(maxlen=OPERATION_STACK_LIMIT)

    def push(self, operation):
        self._stack.append(operation)

    def pop(self):
        if self.is_empty():
            return None
        return self._stack.pop()

    def is_empty(self):
        return not self._stack

    def __len__(self):
        return len(self._stack)


def create_undo_stack():
    return OperationStack()


def push_operation(stack, operation):
    stack.push(operation)


def undo_last_operation(stack):
    return stack.pop()


def has_undo_available(stack):
    return not stack.is_empty()


def get_operation_count(stack):
    return len(stack)
