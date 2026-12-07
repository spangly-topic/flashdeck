# === Stage 25: Топ записей ===
# Project: FlashDeck
import heapq
from typing import Callable, Generic, Iterable, List, TypeVar

T = TypeVar("T")


def top_n(records: Iterable[T], key: Callable[[T], object], n: int) -> List[T]:
    """Return the n records with the highest values of the given key.

    The comparison key is wrapped in a wrapper that negates it so that the
    min-heap maintained by heapq behaves as a max-heap. Records are yielded
    lazily and only the n strongest are kept in memory, which keeps this
    helper efficient for very large decks.
    """

    class _Ranker(Generic[T]):
        __slots__ = ("value", "item")

        def __init__(self, item: T, value: object) -> None:
            self.item = item
            self.value = value

        def __lt__(self, other: "_Ranker[T]") -> bool:
            return self.value > other.value

    if n <= 0:
        return []

    heap: List[_Ranker[T]] = []
    for record in records:
        heap.append(_Ranker(record, key(record)))
        heapq.heappush(heap, heap[-1])
        if len(heap) > n:
            heapq.heappop(heap)

    return [entry.item for entry in sorted(heap, key=lambda entry: entry.value)]


def top_n_by(records: Iterable[T], attribute: str, n: int) -> List[T]:
    """Return the n records with the highest values of an attribute.

    Convenience wrapper around :func:`top_n` that derives the comparison key
    from an attribute name instead of a callable. Useful when decks are
    stored as dictionaries keyed by field names such as "interval".
    """

    return top_n(records, lambda record: record[attribute], n)
