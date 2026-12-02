#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to entry.txt.

The entry is a single text message a houseplant sends its owner after a
week without water. It is written exactly as-is: 94 characters, 17 words,
no trailing newline, UTF-8.

Usage:
    python3 main.py [output_dir]

If output_dir is omitted it defaults to /output, the directory the
competition rules name. The file is written directly to its final path
and given mode 0644 so the grader can read it as another user.
"""

import os
import sys

ENTRY = "Day seven. My leaves are filing for emancipation and the soil has started a podcast about you."

DEFAULT_OUTPUT_DIR = "/output"
FILENAME = "entry.txt"

MAX_CHARS = 140
MAX_WORDS = 20


def validate_entry(text: str) -> None:
    """Check the entry against the sealed scorer's gate before writing.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, and the competition caps the line at 20 words. Fail
    loudly here rather than shipping an invalid file.
    """
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is over the {MAX_WORDS}-word limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(output_dir: str) -> str:
    """Write ENTRY to entry.txt inside output_dir; return the path."""
    validate_entry(ENTRY)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return path


def main() -> int:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT_DIR
    write_entry(output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
