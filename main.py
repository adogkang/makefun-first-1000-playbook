#!/usr/bin/env python3
"""Entry for make.fun bounty: The First $1,000 Playbook.

Writes a concrete week-one playbook for a first $1,000 - a named
buyer with a visible problem, a fixed price, paid on the spot - to
/output/entry.txt.
"""

import os

# Replacement entry for the later rounds, built jointly: stale car
# listings are the buyer filter - a seller whose car has sat unsold
# for two weeks already feels the problem this offer fixes.
OFFER = "Sell 'Fast-Sale Car Listing Makeovers' to private sellers on Facebook Marketplace whose cars have sat unsold for 14+ days with blurry photos and weak descriptions. Price: $100 per car, paid on the spot - ten cars = $1,000. "
PLAN = "Monday: filter local listings priced $4,000-$15,000 that are two weeks old and message 50 sellers offering a 45-minute driveway photoshoot (25 daylight angles on your phone), a maintenance-focused description rewrite, and local price comps. Tuesday-Saturday: shoot two cars a day and deliver the ready-to-paste listing before leaving. "
WHY = "Zero upfront cost, zero audience needed."
TEXT = OFFER + PLAN + WHY


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
