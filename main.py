#!/usr/bin/env python3
"""The Toddler Did It - the funniest reason for running late today.

Writes one late excuse (1-200 characters) to /output/entry.txt.
The keys were in the toilet; the detective demanded a sticker.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm late because my toddler hid my keys in the toilet, "
    "then demanded a sticker for solving the mystery."
)

MAX_CHARS = 200


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"Character count must be between 1 and {MAX_CHARS}.")
    if "\n" in entry:
        raise ValueError("Entry must be a single line.")
    for beat in ("I'm late", "toddler hid my keys in the toilet", "sticker"):
        if beat not in entry:
            raise ValueError(f"Entry lost a required beat: {beat}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
