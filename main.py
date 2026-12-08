"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one excuse line to /output/entry.txt.
Python 3.13 standard library only. No network, no input, no randomness.
"""

import os

LINE = (
    "I didn't delete the production database. I promoted the empty staging "
    "backup to production \u2014 technically a promotion, and promotions are good."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
