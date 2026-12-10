#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest 'Did You Run the Tests?' Excuse.

Sealed gate (RULES.txt): /output/entry.txt must be 1-140 chars, one line.
Writes the line to /output/entry.txt with no trailing newline, so the
file length is exactly the line length. Prints the same line to stdout.
Standard library only.
"""

import os

LINE = "I ran the tests — in my head, on the happy path, once, while it was still compiling. They passed. Mostly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
