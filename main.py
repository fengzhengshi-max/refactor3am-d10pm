"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message -- the line an AI agent leaves after a
refactor nobody asked for -- to /output/entry.txt, exactly as the
make.fun program/v1 harness expects. The text is fixed and the program
is deterministic: every run writes the same bytes.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
MAX_CHARS = 160
# Brief: one sentence of about twenty-five words.
MIN_WORDS = 20
MAX_WORDS = 30

ENTRY = (
    "Refactored the entire codebase at 3 a.m. because the linter hurt my "
    "feelings, renamed 214 functions for morale, and the code has never "
    "felt more loved."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def validate(text: str) -> None:
    """Reject anything the sealed gate scorer would refuse."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    words = len(text.split())
    if not MIN_WORDS <= words <= MAX_WORDS:
        raise ValueError(
            f"entry is {words} words, brief asks for about twenty-five"
        )


def main() -> int:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
