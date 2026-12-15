#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Honest Excuse" by @fusu888.

Writes the one-line excuse to entry.txt in $MAKEFUN_OUTPUT_DIR
(or ./output when the variable is not set).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Truthfully, I opened Q4_forecast_FINAL_v8.xlsx at 4:12, panicked "
    "productively for 48 minutes, and now I need one more hour to make "
    "it look like I used the two weeks you gave me."
)

MAX_CHARS = 280


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"Entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit.", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("Entry must be a single line.", file=sys.stderr)
        return 1
    if not ENTRY or ENTRY != ENTRY.strip():
        print("Entry must be non-empty with no leading/trailing whitespace.", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    if entry_path.read_text(encoding="utf-8") != ENTRY:
        print("Written entry.txt does not match the entry text.", file=sys.stderr)
        return 1
    print(f"Wrote entry.txt ({len(ENTRY)} chars) to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
