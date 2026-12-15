"""Interleave finite or infinite iterables, skipping exhausted inputs."""

from collections import deque
from collections.abc import Iterable, Iterator
from typing import TypeVar

T = TypeVar("T")


def round_robin(*sources: Iterable[T]) -> Iterator[T]:
    """Yield one item per active source per round, in argument order."""
    active = deque(iter(source) for source in sources)
    while active:
        source = active.popleft()
        try:
            value = next(source)
        except StopIteration:
            continue
        active.append(source)
        yield value


if __name__ == "__main__":
    print(list(round_robin("ABC", "d", "ef")))
