#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

One sentence, one exact SOL/USD price call for tomorrow (2026-12-11),
plus the single catalyst behind it.

Basis (Binance SOLUSDT, fetched 2026-12-10 ~10:02 CST):
  - Last price $60.63; 24h range $58.88 - $63.27; +0.98% on the day.
  - SOL ran from the $58.88 low to a $63.27 high, then got rejected hard:
    the last three hourly candles fell from $62.36 to $60.43, with the
    heaviest hourly sell volume of the session (271,980 SOL) on the leg
    down through $61.41 to $60.43.
  - The rejection at $63.27 leaves sellers in control and pressing back
    toward the $58.88 low. A break under that low trips the stops stacked
    beneath it, which is the mechanism that carries price to $58.50.
"""

import os

# The call, kept as ordered fragments so each piece stays readable.
# Joined with single spaces; the trailing period closes the sentence.
ACTION = "breaks below"
TARGET = "$58.50"
DAY = "tomorrow (Dec 11)"
CATALYST = (
    "sellers who rejected the $63.27 high press the $58.88 low "
    "and trigger stops underneath it"
)

FRAGMENTS = ["SOL", ACTION, TARGET, DAY, "as", CATALYST]
CALL = " ".join(FRAGMENTS) + "."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
