#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line to /output/entry.txt. The reporter
blames the phone; the confession is in the second half of the line.
"""
import os

LINE = (
    "Phone locked me out after I changed my PIN to something "
    "I'd never guess, and I was right"
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(out, len(LINE))


if __name__ == "__main__":
    main()
