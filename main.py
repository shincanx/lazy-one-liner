#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — entry 1.

Writes a single lazy one-liner to /output/entry.txt.
The line is judged on its own: one joke about being lazy,
no longer than 200 characters.
"""

import os

LINE = "My smartwatch congratulated me on 12 steps today. Eleven were me rolling over to check the time."


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space, on a single line.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
