#!/usr/bin/env python3
"""Writes the GPS one-liner entry to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Your destination is 40 minutes away. "
    "It has been 40 minutes away for the last hour. "
    "We are making excellent progress."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
