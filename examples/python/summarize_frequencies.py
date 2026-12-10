"""Summarize the most frequent hashable values in a stream."""

from collections import Counter
from collections.abc import Hashable, Iterable
from typing import TypeVar

T = TypeVar("T", bound=Hashable)


def most_frequent(values: Iterable[T], limit: int) -> list[tuple[T, int]]:
    """Return up to limit item-count pairs. Ties follow first-seen order."""
    if limit < 0:
        raise ValueError("Limit cannot be negative")
    if limit == 0:
        return []
    return Counter(values).most_common(limit)


if __name__ == "__main__":
    print(most_frequent(["warn", "info", "warn", "error"], 2))
