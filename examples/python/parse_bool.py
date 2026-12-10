"""Parse common boolean values from configuration text."""


def parse_bool(text: str) -> bool:
    """Raise ValueError when the input does not represent a boolean."""
    value = text.strip().casefold()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Invalid boolean value: {text!r}")


if __name__ == "__main__":
    print(parse_bool(" YES "))
