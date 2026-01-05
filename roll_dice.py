#!/usr/bin/env python3
"""Roll an 8-sided die 1000 times using cryptographically secure randomness."""

import json
import secrets

ROLLS = 1000
SIDES = 8
OUTPUT_FILE = "rolls.json"


def main():
    results = [secrets.randbelow(SIDES) + 1 for _ in range(ROLLS)]
    with open(OUTPUT_FILE, "w") as f:
        json.dump(results, f)
    print(f"Rolled {ROLLS} times, saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
