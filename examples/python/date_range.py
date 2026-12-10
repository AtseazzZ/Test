"""Iterate calendar dates in a half-open interval."""

from collections.abc import Iterator
from datetime import date, timedelta


def date_range(start: date, stop: date) -> Iterator[date]:
    """Yield each day from start up to, but excluding, stop."""
    day = start
    while day < stop:
        yield day
        day += timedelta(days=1)


if __name__ == "__main__":
    print([day.isoformat() for day in date_range(date(2024, 2, 28), date(2024, 3, 2))])
