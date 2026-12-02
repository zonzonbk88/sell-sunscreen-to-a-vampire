#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire in One Line — entry program.

Writes the one-line pitch to /output/entry.txt when run.
"""

import os

ENTRY = "Last sunburn: 1347. Next one, with SPF 100: 2347."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
