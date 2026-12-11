"""Keep a number inside an inclusive range."""


def clamp(value: float, lower: float, upper: float) -> float:
    """Return the nearest bound when value falls outside the range."""
    if lower > upper:
        raise ValueError("lower bound must not exceed upper bound")
    return max(lower, min(value, upper))


if __name__ == "__main__":
    print(clamp(12, 0, 10))
