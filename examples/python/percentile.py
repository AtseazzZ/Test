"""Compute an interpolated percentile without mutating the input."""

from collections.abc import Iterable


def percentile(values: Iterable[float], percent: float) -> float:
    """Return the linear-interpolated percentile in the inclusive range 0..100."""
    data = sorted(values)
    if not data:
        raise ValueError("values must not be empty")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    position = (len(data) - 1) * percent / 100
    lower = int(position)
    upper = min(lower + 1, len(data) - 1)
    return data[lower] + (data[upper] - data[lower]) * (position - lower)
