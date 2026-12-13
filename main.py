#!/usr/bin/env python3
"""make.fun free bounty entry writer.

Writes the single-line entry to ``/output/entry.txt`` using only the Python
standard library. Output is deterministic and has no trailing newline.
"""

from __future__ import annotations

import os
import sys

# Calibrated entry text: one line, at most MAX_CHARS characters.
# The wording is final and must not change.
ENTRY_TEXT = (
    "★★☆☆☆ He hoards 214 healing potions, drinks none 'for the boss,' "
    "then dies to a tutorial slime — apparently I'm the consumable."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 199


class EntryValidationError(ValueError):
    """Raised when the entry violates format constraints."""


def validate_entry(text: str) -> str:
    """Return ``text`` if it is non-empty, single-line, and short enough."""
    if not text:
        raise EntryValidationError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise EntryValidationError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise EntryValidationError(
            f"entry exceeds {MAX_CHARS} characters (got {len(text)})"
        )
    return text


def build_entry() -> str:
    """Validate and return the final entry text."""
    return validate_entry(ENTRY_TEXT)


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the validated entry to ``path`` with no trailing newline."""
    text = build_entry()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def main() -> int:
    """Write the entry and report its character count."""
    text = write_entry()
    sys.stdout.write(f"wrote {OUTPUT_PATH} ({len(text)} chars)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
