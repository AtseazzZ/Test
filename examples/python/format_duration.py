"""Format whole elapsed seconds for progress logs."""


def format_duration(seconds: int) -> str:
    """Return HH:MM:SS with unbounded hours and an optional minus sign."""
    sign = "-" if seconds < 0 else ""
    minutes, seconds = divmod(abs(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{sign}{hours:02}:{minutes:02}:{seconds:02}"


if __name__ == "__main__":
    print(format_duration(90061))
