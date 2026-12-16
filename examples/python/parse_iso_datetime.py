"""Parse ISO 8601 timestamps, including a trailing Z timezone marker."""

from datetime import datetime


def parse_iso_datetime(value: str) -> datetime:
    """Parse an ISO 8601 date/time string using the standard library.

    A timezone offset is preserved. Naive timestamps remain naive so callers
    can decide which timezone applies to them.
    """
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    normalized = value[:-1] + "+00:00" if value.endswith(("Z", "z")) else value
    try:
        return datetime.fromisoformat(normalized)
    except ValueError as error:
        raise ValueError(f"invalid ISO 8601 datetime: {value!r}") from error


if __name__ == "__main__":
    print(parse_iso_datetime("2026-12-16T09:00:00Z"))
