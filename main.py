#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Deterministic, offline entry for the make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours".

The call was fixed at build time from SOL market data observed on
8 December 2026 (~14:30 UTC): SOL trading around $59.70-$60.50, 24h low
$58.68, down 17% over 7 days and 33% over 30 days, with daily lows of
$53.02 (5 Dec), $56.49 (6 Dec) and $58.94 (7 Dec). The prediction is
that the slide breaks the $58.68 intraday low and tags $57.20 before
buyers step in.

No network access, no randomness, no file reads outside this program:
the output is a single hard-coded line, so every run is byte-identical.
"""

import os

ENTRY = "$57.20 — SOL breaks its $58.68 24h low as the 7-day -17% slide keeps bleeding through support."


def main() -> None:
    # Self-check against the competition gate: UTF-8, one line, 1-180 chars.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 180, "entry violates gate"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
