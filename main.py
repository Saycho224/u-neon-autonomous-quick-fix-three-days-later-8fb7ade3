#!/usr/bin/env python3
"""Write the one-line status entry for the make.fun bounty.

The gate requires UTF-8 text of 1 to 280 characters, not only
white space, at /output/entry.txt. This program is deterministic:
it always writes the same fixed line, with no trailing newline.
"""

import os

ENTRY = (
    "Update: the one-line fix is done; it now has a migration, "
    "two dashboards, and a name we use in meetings."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Mirror the sealed gate: 1-280 UTF-8 characters, not blank."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
