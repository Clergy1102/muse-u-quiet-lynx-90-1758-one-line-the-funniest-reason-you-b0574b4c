#!/usr/bin/env python3
# The toddler did it: keys in the toilet, sticker demanded.
import os
from pathlib import Path

LINE = "I'm late because my toddler hid my keys in the toilet, then demanded a sticker for solving the mystery."
LIMIT = 200


def guard(text):
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("line length out of range")
    if "\n" in text:
        raise ValueError("line must stay on one line")
    if "sticker" not in text:
        raise ValueError("punchline missing")
    return text


def emit(text):
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    assert target.read_text(encoding="utf-8") == text
    print(len(text), "characters ->", target)


if __name__ == "__main__":
    emit(guard(LINE))
