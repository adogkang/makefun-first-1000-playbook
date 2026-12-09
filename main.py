#!/usr/bin/env python3
"""Entry for make.fun bounty: The First $1,000 Playbook.

Writes a concrete week-one playbook for a first $1,000 - buyer, price
and payment fixed before the work starts - to /output/entry.txt.
"""

import os

# The playbook in three parts: the offer (a service businesses already
# pay for, priced and paid upfront), the 7-day execution, and the reason
# it lands - buyer, price and payment all come before the work.
OFFER = "Week one, $1,000, no audience needed. Pick one boring service local businesses already pay for: turning their phone photos into daily social posts. "
WEEK = "Day 1: use a free AI agent to build 3 sample posts for 10 cafes near you. Day 2: walk in, show the samples, offer a 7-day pack of 7 posts for $250, paid upfront by bank transfer or e-wallet - you need 4 yeses. Days 3-6: the agent drafts every post from the owner's photos in 20 minutes a day; you check facts, schedule, deliver. Day 7: send results, offer month two at $600. "
WHY = "Startup cost: $0 beyond your phone and free tool tiers. The money lands because the buyer, price, and payment come before the work - not after the views."
TEXT = OFFER + WEEK + WHY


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
