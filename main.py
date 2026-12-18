#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty.

The entry is a single sentence, 1-160 characters, written as UTF-8 to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (or ``/output`` when the
environment variable is not set).
"""

import os
from pathlib import Path

ENTRY = (
    "Day 3 status: the five-minute task now has a changelog, a standup, "
    "and a ticket titled 'Who approved starting this?'"
)

MIN_CHARS = 1
MAX_CHARS = 160


def output_path() -> Path:
    """Return the path of the entry file the grader will read."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(written)}"
    )
    # The gate is one line / one sentence: no line breaks, and the entry
    # must end with sentence punctuation.
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    # Allow a closing quote after the punctuation (the entry ends "?'").
    assert written.rstrip("'\"").endswith((".", "!", "?")), (
        "entry must end a sentence"
    )


if __name__ == "__main__":
    main()
