#!/usr/bin/env python3
"""Write a funny one-line text from grandma."""
import os

ENTRY = (
    "Dear, doctor says I'm shrinking, so I must eat more cake to stay "
    "grounded. Finally, advice I trust! Love, GRANDMA"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    assert "GRANDMA" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
