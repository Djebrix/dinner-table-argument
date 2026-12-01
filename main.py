#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one original, unpopular food opinion to /output/entry.txt.
Python 3 standard library only. Deterministic: same bytes every run.
"""

import os

SENTENCE = (
    "If your steak needs sauce, you didn't cook a steak, "
    "you built a delivery vehicle for sauce."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
