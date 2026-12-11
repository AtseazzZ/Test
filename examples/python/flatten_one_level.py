"""Flatten one level while treating strings as scalar values."""

from collections.abc import Iterable
from typing import TypeVar


T = TypeVar("T")


def flatten_one_level(groups: Iterable[Iterable[T]]) -> list[T]:
    """Concatenate child iterables in their original order."""
    return [value for group in groups for value in group]


if __name__ == "__main__":
    print(flatten_one_level([[1, 2], [3], [4, 5]]))
