#!/usr/bin/env python3
"""One-line grilled-cheese recipe — write the entry line.

Writes the entry to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``) and prints it. Standard library only; no network.
"""
import os
from pathlib import Path

MAX_CHARS = 200
QUOTE_CHARS = ('"', "'", "“", "”", "‘", "’")

LINE = "On sourdough, layer sharp cheddar and Gruyère over a whisper of Dijon, mayo the outsides, cook 4 minutes per side on low, and press once with a warm lid for a shattering crust and molten pull."


def validate(text):
    """Return ``text`` if it satisfies every entry rule, else raise.

    Rules: a non-empty string, no leading/trailing whitespace, a
    single line, at most ``MAX_CHARS`` characters, and no quote
    characters (straight or curly). Each failure names the specific
    problem so a bad edit is obvious from the error alone.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be a string, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARS}"
        )
    found = [char for char in QUOTE_CHARS if char in text]
    if found:
        raise ValueError(f"entry must not contain quotes; found {found!r}")
    return text


def output_path():
    """Return the entry.txt path under $MAKEFUN_OUTPUT_DIR (or /output)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(text=LINE):
    """Validate ``text``, write it plus a trailing newline, return the path."""
    validate(text)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main():
    """Write the validated entry line and echo it to stdout."""
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
