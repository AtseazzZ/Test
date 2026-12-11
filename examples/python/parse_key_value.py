"""Parse one key-value entry with whitespace around the separator."""

from collections.abc import Mapping


def parse_key_value(line: str, *, separator: str = "=") -> tuple[str, str]:
    """Return a stripped key and value, rejecting missing or empty keys."""
    if not separator:
        raise ValueError("separator must not be empty")
    key, split, value = line.partition(separator)
    if not split or not key.strip():
        raise ValueError("line must contain a non-empty key")
    return key.strip(), value.strip()


if __name__ == "__main__":
    print(parse_key_value(" retries = 3 "))
