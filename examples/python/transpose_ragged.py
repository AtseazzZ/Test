"""Transpose ragged rows, padding missing cells with a fill value."""

from collections.abc import Iterable
from typing import TypeVar


T = TypeVar("T")


def transpose_ragged(rows: Iterable[Iterable[T]], fill: T | None = None) -> list[list[T | None]]:
    """Return columns up to the longest row."""
    materialized = [list(row) for row in rows]
    width = max((len(row) for row in materialized), default=0)
    return [[row[index] if index < len(row) else fill for row in materialized] for index in range(width)]


if __name__ == "__main__":
    print(transpose_ragged([[1, 2], [3], [4, 5, 6]]))
