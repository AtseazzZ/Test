"""Generate exponential backoff delays with an optional cap."""

import math


def retry_delays(
    initial: float, factor: float, limit: int, *, cap: float | None = None
) -> list[float]:
    """Return limit delays. A cap bounds every delay, including the first."""
    if not math.isfinite(initial) or initial < 0:
        raise ValueError("initial must be finite and non-negative")
    if not math.isfinite(factor) or factor < 1:
        raise ValueError("factor must be finite and at least one")
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 0:
        raise ValueError("limit must be a non-negative integer")
    if cap is not None and (not math.isfinite(cap) or cap < 0):
        raise ValueError("cap must be finite and non-negative")
    delay = float(initial)
    delays = []
    for index in range(limit):
        if cap is not None:
            delay = min(delay, cap)
        if not math.isfinite(delay):
            raise OverflowError("delay exceeded finite range; supply a cap")
        delays.append(delay)
        if index + 1 < limit:
            delay *= factor
    return delays


if __name__ == "__main__":
    print(retry_delays(0.5, 2, 5))
