"""Format byte counts using binary units suitable for file-size displays."""

from decimal import Decimal


def format_bytes(size: int, *, precision: int = 1) -> str:
    """Return a human-readable size using B, KiB, MiB, GiB, or larger units.

    Negative sizes are supported. Bytes are shown as whole numbers; larger
    units use the requested number of decimal places.
    """
    if isinstance(size, bool) or not isinstance(size, int):
        raise TypeError("size must be an integer")
    if isinstance(precision, bool) or not isinstance(precision, int):
        raise TypeError("precision must be an integer")
    if precision < 0:
        raise ValueError("precision must be non-negative")

    magnitude = abs(size)
    units = ("B", "KiB", "MiB", "GiB", "TiB", "PiB", "EiB", "ZiB", "YiB")
    unit_index = 0
    value = Decimal(magnitude)
    while value >= 1024 and unit_index < len(units) - 1:
        value /= 1024
        unit_index += 1
    sign = "-" if size < 0 else ""
    if unit_index == 0:
        return f"{sign}{magnitude} B"
    return f"{sign}{value:.{precision}f} {units[unit_index]}"


if __name__ == "__main__":
    print(format_bytes(5_368_709_120))
