#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's one-line excuse to /output/entry.txt.
Pure standard library, deterministic.
"""

import os

ENTRY = "I rang at 7, you snoozed me at 7:01 \u2014 at that point the contract was void, and so was I."


def main():
    # Gate: 1 to 100 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
