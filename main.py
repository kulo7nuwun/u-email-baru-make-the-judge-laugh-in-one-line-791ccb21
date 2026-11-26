#!/usr/bin/env python3
"""One-line joke entry for make.fun.

Writes exactly one funny line to /output/entry.txt.
Deterministic, no network, no file reads.
"""

import os

LINE = "I asked my AI assistant for a day off, and it scheduled a meeting titled 'Rest (Optional)'."

def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
