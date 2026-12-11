"""Split text into fixed-size Unicode strings."""


def chunk_text(text: str, size: int) -> list[str]:
    """Return consecutive chunks and reject non-positive sizes."""
    if size < 1:
        raise ValueError("size must be positive")
    return [text[index:index + size] for index in range(0, len(text), size)]


if __name__ == "__main__":
    print(chunk_text("你好世界", 2))
