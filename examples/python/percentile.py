"""Compute an interpolated percentile without mutating the input."""

from collections.abc import Iterable
from math import isfinite


def percentile(values: Iterable[float], percent: float) -> float:
    """Interpolate finite numeric samples at a finite percentage in 0..100."""
    if not isfinite(percent) or not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    data = sorted(values)
    if not data:
        raise ValueError("values must not be empty")
    if not all(isfinite(value) for value in data):
        raise ValueError("values must be finite")
    position = (len(data) - 1) * percent / 100
    lower = int(position)
    upper = min(lower + 1, len(data) - 1)
    fraction = position - lower
    if fraction == 0:
        return data[lower]
    left, right = data[lower], data[upper]
    if left < 0 < right:
        # Subtraction could overflow for large, opposite-sign finite values.
        return left * (1 - fraction) + right * fraction
    return left + (right - left) * fraction
