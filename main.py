#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes the single proof-of-humanity sentence to /output/entry.txt
(exact UTF-8 bytes) and prints it to stdout. Standard library only,
no network. Deterministic: the same line, byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = (
    "I apologized to a Roomba, mourned a dead houseplant, and rehearse "
    "shower arguments I'll never have \u2014 no machine is this pathetic."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """One sentence, one line, at most 25 words."""
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text.split()) <= 25, "entry must be at most 25 words"


def main() -> int:
    validate_entry(ENTRY)
    # The entry is exactly one sentence: a single period, at the end.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(f"({len(ENTRY)} chars) " + ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
