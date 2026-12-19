"""Entry for Funniest Excuse for Missing a Meeting."""

import os
from pathlib import Path

LINE = "My cat stepped on my keyboard, resigned on my behalf, and accepted a counteroffer."


def validate_line(text: str) -> str:
    """Ensure the excuse is a single trimmed non-empty line."""
    if not isinstance(text, str):
        raise TypeError("Excuse line must be a string.")
    if not text or not text.strip():
        raise ValueError("Excuse line must not be empty.")
    if text != text.strip():
        raise ValueError("Excuse line must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Excuse line must be a single line.")
    return text


def get_output_path() -> Path:
    """Resolve the target entry.txt path from MAKEFUN_OUTPUT_DIR or /output."""
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    target_dir = Path(raw_dir) if raw_dir else Path("/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / "entry.txt"


def main() -> None:
    line = validate_line(LINE)
    payload = f"{line}\n"
    entry_path = get_output_path()
    entry_path.write_text(payload, encoding="utf-8", newline="\n")
    if entry_path.read_text(encoding="utf-8") != payload:
        raise RuntimeError(f"Verification failed for written file: {entry_path}")
    print(line)


if __name__ == "__main__":
    main()
