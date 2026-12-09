#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes a single sharp ETH call for the next trading day (10 Dec 2026)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call was written from live market data checked at build time
(9 Dec 2026 ~07:12 WIB): ETH ~$1,430 (CoinGecko $1,429.90, Kraken
$1,430.53), up ~15% from the $1,243 low of the 5 Dec quantum-scare
flush, with the Federal Reserve rate decision due today, 9 Dec 2026.

Deterministic: no network, no clock reads, no randomness. Two runs
produce byte-identical output.
"""

import os

# Levels behind the call (USD). The call text below is built from them so
# the numbers in the entry and the numbers the entry reasons about cannot
# drift apart; the written text is unchanged by this refactor.
TARGET_USD = 1500
FLUSH_LOW_USD = 1243
INVALIDATION_USD = 1400

ENTRY = (
    f"ETH grinds up to ${TARGET_USD:,} tomorrow as today's Fed rate decision lifts "
    f"risk appetite after the quantum-scare flush to ${FLUSH_LOW_USD:,}. Wrong if ETH "
    f"prints an hourly close below ${INVALIDATION_USD:,}: the relief bounce fails and the "
    "downtrend resumes."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text.encode("utf-8")) <= 240:
        raise ValueError(
            "entry must be 1-240 UTF-8 chars, got "
            f"{len(text.encode('utf-8'))}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
