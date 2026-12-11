"""Parse decimal integer text with optional surrounding whitespace."""


def parse_int(text: str, *, base: int = 10) -> int:
    """Convert text to an integer and validate the requested base."""
    if not 2 <= base <= 36:
        raise ValueError("base must be between 2 and 36")
    try:
        return int(text.strip(), base)
    except ValueError as error:
        raise ValueError(f"invalid base-{base} integer: {text!r}") from error


if __name__ == "__main__":
    print(parse_int(" ff ", base=16))
