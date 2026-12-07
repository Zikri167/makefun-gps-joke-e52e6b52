#!/usr/bin/env python3
"""GPS joke entry: writes one spoken navigation line to /output/entry.txt."""

import os
import sys


def build_line() -> str:
    distance = "In 200 feet"
    instruction = "turn left onto the road we just left"
    framing = "past the same gas station for the third time, which I will be calling a victory lap"
    return f"{distance}, {instruction}, {framing}."


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not (1 <= len(line) <= 200):
        raise ValueError(f"entry length {len(line)} outside 1-200 characters")
    if len(line.encode("utf-8")) > 800:
        raise ValueError("entry exceeds sane UTF-8 byte bound")


def main() -> int:
    line = build_line()
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
