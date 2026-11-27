#!/usr/bin/env python3
"""Write one funny sick-day excuse to /output/entry.txt.

The excuse is a single line, under 200 characters, that someone could
send to their boss to call in sick: half believable, fresh, with the
twist landing at the end.
"""

import os

ENTRY = (
    "sorry can't come in today, my neighbour's drone got tangled in my "
    "washing line and now it's livestreaming my laundry to 400 people"
)


def main():
    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
