#!/usr/bin/env python3
"""Write today's tiny invented holiday to /output/entry.txt.

The holiday celebrates going out with no errand at all and
returning with something small that was only noticed, not bought.
"""

import os
from pathlib import Path

HOLIDAY_NAME = "Reverse Errand Day"
CELEBRATION = (
    "go out for nothing on purpose, and come home carrying one "
    "noticed thing \u2014 a smell, a color, a stranger's laugh"
)
ENTRY = f"{HOLIDAY_NAME}: {CELEBRATION}."


def write_entry(destination: Path) -> str:
    """Validate the one-line holiday and write it as UTF-8 text."""
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    print(write_entry(output))
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
