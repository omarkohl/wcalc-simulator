#!/usr/bin/env python3
"""Analyze dice rolls and generate a markdown report."""

import json

INPUT_FILE = "rolls.json"
OUTPUT_FILE = "results.md"

BASE_URL = "https://w.ratfr.de/#v=2&c=The+8-sided+die+will+show+an+8&d=We+roll+a+regular+D8+die+once+and+record+the+result.&s=eur&pn=Omar%2CBlaise&pb=10%2C10&ol=Yes%2CNo&pp=12.5%2C%2C20%2C"

OMAR_PAYS = 1.26  # Omar pays Blaise when outcome is 8
BLAISE_PAYS = 0.24  # Blaise pays Omar when outcome is not 8


def main():
    with open(INPUT_FILE) as f:
        rolls = json.load(f)

    # Calculate totals
    eights = sum(1 for r in rolls if r == 8)
    others = len(rolls) - eights

    omar_total = eights * OMAR_PAYS
    blaise_total = others * BLAISE_PAYS
    net = blaise_total - omar_total  # positive = Omar receives, negative = Blaise receives

    # Build markdown
    lines = ["# Dice Roll Results\n"]

    # Summary at top
    lines.append("## Summary\n")
    lines.append(f"- **Total rolls:** {len(rolls)}")
    lines.append(f"- **Eights rolled:** {eights}")
    lines.append(f"- **Other outcomes:** {others}")
    lines.append(f"- **Omar paid Blaise:** €{omar_total:.2f}")
    lines.append(f"- **Blaise paid Omar:** €{blaise_total:.2f}")

    if net > 0:
        lines.append(f"\n**Net result:** Blaise owes Omar **€{net:.2f}**\n")
    elif net < 0:
        lines.append(f"\n**Net result:** Omar owes Blaise **€{-net:.2f}**\n")
    else:
        lines.append("\n**Net result:** Even - no money owed\n")

    # Individual rolls
    lines.append("## Individual Rolls\n")
    lines.append("| # | Outcome | Result | Payment |")
    lines.append("|---|---------|--------|---------|")

    for i, outcome in enumerate(rolls, 1):
        if outcome == 8:
            url = f"{BASE_URL}&r=0"
            result = "Yes"
            payment = "Omar pays Blaise €1.26"
        else:
            url = f"{BASE_URL}&r=1"
            result = "No"
            payment = "Blaise pays Omar €0.24"

        lines.append(f"| {i} | [{outcome}]({url}) | {result} | {payment} |")

    with open(OUTPUT_FILE, "w") as f:
        f.write("\n".join(lines))

    # Print net amount
    if net > 0:
        print(f"Blaise owes Omar €{net:.2f}")
    elif net < 0:
        print(f"Omar owes Blaise €{-net:.2f}")
    else:
        print("Even - no money owed")


if __name__ == "__main__":
    main()
