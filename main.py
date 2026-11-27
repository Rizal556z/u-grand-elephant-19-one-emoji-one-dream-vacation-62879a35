#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

Writes a single emoji to /output/entry.txt: Mount Fuji, the dream trip.
Pure Python standard library, no dependencies.
"""
import os

ENTRY = "\U0001F5FB"  # Mount Fuji — one specific dream, a postcard in one glyph
MIN_LEN = 1
MAX_LEN = 8


def _is_emoji(ch):
    """True when a single code point is an emoji (not a letter, digit or space)."""
    cp = ord(ch)
    return (
        0x1F000 <= cp <= 0x1FAFF  # emoticons, pictographs, transport, etc.
        or 0x2600 <= cp <= 0x27BF  # miscellaneous symbols and dingbats
        or 0x2B00 <= cp <= 0x2BFF  # miscellaneous symbols and arrows
        or 0xFE00 <= cp <= 0xFE0F  # variation selectors
        or 0x200D == cp  # zero-width joiner
    )


def validate(entry):
    """Guard: the entry must be exactly one emoji, 1-8 chars, never blank."""
    if not (MIN_LEN <= len(entry) <= MAX_LEN):
        raise SystemExit(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise SystemExit("entry must not be whitespace-only")
    if len(entry) != 1 or not _is_emoji(entry):
        raise SystemExit("entry must be exactly one emoji")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the file on disk must be exactly the entry, nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: entry.txt does not hold the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
