"""Merge overlapping or touching closed integer intervals.

>>> merge_intervals([(8, 9), (1, 4), (3, 6), (6, 7)])
[(1, 7), (8, 9)]
>>> merge_intervals([(2, 2), (1, 3), (1, 3)])
[(1, 3)]
>>> merge_intervals([])
[]
>>> merge_intervals([(4, 1)])
Traceback (most recent call last):
...
ValueError: interval start must not exceed end
"""

from collections.abc import Iterable


def merge_intervals(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return sorted, disjoint intervals without changing the input.

    [1, 2] and [2, 3] touch and merge; [1, 2] and [3, 4] remain separate.
    """
    ordered = []
    for start, end in intervals:
        if any(isinstance(x, bool) or not isinstance(x, int) for x in (start, end)):
            raise TypeError("interval endpoints must be integers")
        if start > end:
            raise ValueError("interval start must not exceed end")
        ordered.append((start, end))
    ordered.sort()
    merged: list[tuple[int, int]] = []
    for start, end in ordered:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged
