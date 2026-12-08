"""Emit the Dandelion Drift v3 pitch as the judged entry.

The pitch lives in pitch.txt beside this file. This script reads it,
sanity-checks the contest's shape rules (four labelled lines, at most
120 words, between 1 and 800 characters), and writes it verbatim to
/output/entry.txt. Nothing here touches the network, the clock, or any
random source, so repeated runs produce the same file byte for byte.
"""

from __future__ import annotations

import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "pitch.txt"
TARGET = Path("/output/entry.txt")

MAX_CHARS = 800
MAX_WORDS = 120
EXPECTED_LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def read_pitch() -> str:
    return SOURCE.read_text(encoding="utf-8")


def check_pitch(text: str) -> list[str]:
    """Return the non-blank lines, or fail loudly when the shape is off."""
    if not text.strip():
        sys.exit("pitch is only whitespace")
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != len(EXPECTED_LABELS):
        sys.exit(f"pitch needs {len(EXPECTED_LABELS)} lines, saw {len(lines)}")
    for label, line in zip(EXPECTED_LABELS, lines):
        if not line.startswith(label):
            sys.exit(f"line {label!r} is missing or out of order: {line!r}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        sys.exit(f"pitch has {word_count} words, over the {MAX_WORDS} limit")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"pitch has {len(text)} characters, outside 1-{MAX_CHARS}")
    return lines


def main() -> int:
    text = read_pitch()
    lines = check_pitch(text)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8", newline="\n")
    words = len(text.split())
    print(
        f"wrote {TARGET}: {len(lines)} lines, {words} words, "
        f"{len(text)} chars, {len(text.encode('utf-8'))} bytes"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
