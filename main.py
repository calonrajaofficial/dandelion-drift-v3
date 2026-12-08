"""Dandelion Drift v3 pitch entry.

Reads the four-line pitch from pitch.txt next to this file and writes it
unchanged to /output/entry.txt. Deterministic: no network, no randomness,
no clock; two runs write byte-identical output.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PITCH_PATH = os.path.join(HERE, "pitch.txt")
OUT_PATH = "/output/entry.txt"


def main():
    with open(PITCH_PATH, "r", encoding="utf-8") as f:
        pitch = f.read()
    # The pitch is exactly four lines, within 120 words and 800 characters.
    lines = [line for line in pitch.splitlines() if line.strip()]
    if len(lines) != 4:
        print(f"pitch must have exactly 4 lines, found {len(lines)}", file=sys.stderr)
        return 1
    words = len(pitch.split())
    if words > 120:
        print(f"pitch has {words} words, over the 120-word limit", file=sys.stderr)
        return 1
    if not 1 <= len(pitch) <= 800:
        print(f"pitch has {len(pitch)} characters, outside 1-800", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(pitch)
    print(f"wrote {OUT_PATH}: {len(lines)} lines, {words} words, {len(pitch)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
