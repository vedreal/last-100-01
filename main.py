#!/usr/bin/env python3
"""Entry for make.fun: What You'd Do With Your Last $100.

Writes one line (<= 280 chars) to /output/entry.txt.
"""

import os

LINE = (
    "I'd spend my last $100 taking my mum out to dinner, "
    "because she's the only person who never once asked me to pay her back."
)


def main() -> None:
    # The entry is exactly one line: no trailing newline, so the file's
    # byte count is the line's character count (122) and the gate sees
    # a single line of plain UTF-8 text.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
