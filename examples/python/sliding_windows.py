"""Yield overlapping fixed-width windows from an iterable."""

from collections import deque
from collections.abc import Iterable, Iterator
from typing import TypeVar

T = TypeVar("T")


def sliding_windows(values: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:
    """Yield full windows only. The window size must be positive."""
    if size < 1:
        raise ValueError("Window size must be positive")
    window: deque[T] = deque(maxlen=size)
    for value in values:
        window.append(value)
        if len(window) == size:
            yield tuple(window)


if __name__ == "__main__":
    print(list(sliding_windows([2, 4, 6, 8], 3)))
