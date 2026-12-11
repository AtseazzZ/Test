"""Generate bounded exponential backoff delays."""


def retry_delays(initial: float, factor: float, limit: int) -> list[float]:
    """Return limit delays, validating non-negative parameters."""
    if initial < 0 or factor < 1 or limit < 0:
        raise ValueError("initial, factor, and limit must be non-negative")
    return [min(initial * factor** index, initial * factor ** (limit - 1)) for index in range(limit)] if limit else []


if __name__ == "__main__":
    print(retry_delays(0.5, 2, 5))
