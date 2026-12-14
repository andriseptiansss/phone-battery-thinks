#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one line, 25 words or fewer, in the voice of a phone
battery at 3%, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default
/output).
"""

import os
from pathlib import Path

TEXT = (
    "3% left after 47 minutes of axe-restoration videos and one "
    "ignored call from mum, and now i'm your train ticket, "
    "apparently."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
# Brief: one line, 25 words or fewer, battery at 3%.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 200
MAX_WORDS = 25


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be {MAX_WORDS} words or fewer")
    if "3%" not in text:
        raise ValueError("battery must be at 3%")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT), len(TEXT.split()))


if __name__ == "__main__":
    main()
