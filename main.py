#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun entry.

Writes a single pitch line (200 characters or fewer) to /output/entry.txt.
Pure Python standard library; deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "Sharks, meet the Bluetooth Toaster: it toasts your bread from "
    "another room, so by the time you arrive it's cold \u2014 breakfast, "
    "now with extra steps and zero warmth."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
