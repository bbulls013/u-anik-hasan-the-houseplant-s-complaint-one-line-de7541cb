#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes one single-line text message to /output/entry.txt: the text a
thirsty houseplant sends its owner after a week without water.
Stdlib only, fully deterministic.
"""

import os

ENTRY = (
    "Day seven: soil's a brick, leaves are down, "
    "and you watered the plastic fern twice, genius."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
