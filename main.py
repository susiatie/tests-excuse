#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line to /output/entry.txt, no trailing newline.
Gate: entry.txt holds 1-140 chars on a single line."""
from pathlib import Path

ENTRY = "I ran the tests — in my head, on the happy path, once, while it was still compiling. They passed. Mostly."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
