"""Entry for make.fun: The Funniest Excuse for Missing a Meeting."""

EXCUSE = (
    "My cat stepped on my keyboard, resigned on my behalf, "
    "and accepted a counteroffer."
)


def get_excuse() -> str:
    """Return the validated single-line excuse."""
    excuse = EXCUSE.strip()
    if not excuse or "\n" in excuse:
        raise ValueError("Excuse must be a single non-empty line.")
    word_count = len(excuse.split())
    if not 12 <= word_count <= 17:
        raise ValueError(f"Excuse word count {word_count} outside 12-17 range.")
    return excuse


def main() -> None:
    print(get_excuse())


if __name__ == "__main__":
    main()
