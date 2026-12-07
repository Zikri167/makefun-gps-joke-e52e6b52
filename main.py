#!/usr/bin/env python3
"""GPS joke entry: one spoken navigation line, written to /output/entry.txt."""
import os
import sys


def build_line() -> str:
    opening = "Dirt road ahead — please continue;"
    middle = "my map ends at the gravel,"
    punchline = "so I shall navigate on confidence alone."
    return " ".join([opening, middle, punchline])


def main() -> int:
    line = build_line()
    if not line.strip():
        print("gate fail: empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate fail: not a single line", file=sys.stderr)
        return 1
    if len(line) < 1 or len(line) > 200:
        print(f"gate fail: length {len(line)}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print(f"ok: {len(line)} chars, {len(line.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
