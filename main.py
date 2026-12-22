#!/usr/bin/env python3
"""Write the one-line pajama excuse entry."""

import os

ENTRY = (
    "My neighbor across the street has watched me water plants in these "
    "pajamas since Tuesday; changing now would ruin continuity in his "
    "morning show."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
