"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one excuse line to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

# The excuse is assembled from its two beats — the denial and the reframe —
# so each half can be tuned without touching the other.
DENIAL = "I didn't delete the production database."
REFRAME = (
    "I promoted the empty staging backup to production \u2014 technically "
    "a promotion, and promotions are good."
)
LINE = DENIAL + " " + REFRAME

MAX_CHARS = 180  # the competition gate: /output/entry.txt must be 1-180 chars


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
