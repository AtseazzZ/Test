"""Parse nonnegative H:MM:SS durations with optional decimal seconds.

>>> parse_clock_duration('25:01:02.125')
Decimal('90062.125')
>>> parse_clock_duration('0:00:00')
Decimal('0')
>>> parse_clock_duration('1:60:00')
Traceback (most recent call last):
...
ValueError: expected H:MM:SS with minutes and seconds below 60
>>> parse_clock_duration('-1:00:00')
Traceback (most recent call last):
...
ValueError: expected H:MM:SS with minutes and seconds below 60
"""

from decimal import Decimal, localcontext
import re


def parse_clock_duration(text: str) -> Decimal:
    """Return exact seconds; hours are unbounded and whitespace is rejected."""
    match = re.fullmatch(r"([0-9]+):([0-5][0-9]):([0-5][0-9](?:\.[0-9]+)?)", text)
    if match is None:
        raise ValueError("expected H:MM:SS with minutes and seconds below 60")
    hours, minutes, seconds = match.groups()
    # Enough precision for all input digits plus multiplication/carry digits.
    with localcontext() as context:
        context.prec = max(context.prec, len(text) + 4)
        return Decimal(hours) * 3600 + Decimal(minutes) * 60 + Decimal(seconds)
