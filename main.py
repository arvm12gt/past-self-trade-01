#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line (132 characters, cap 280; our own bar 140) to
/output/entry.txt.

The line is a message to my past self, 9:41 a.m., about to 10x-long
BTC at $60,177 on 3 December 2026, hours before the NSA/CISA
post-quantum warning sent BTC $60,177 -> $50,730 and then swept the
$42,000 liquidity: the quantum headline beats the stop-loss to
$42,000 before the coffee goes cold.
"""

import os

ENTRY = (
    "You, 9:41 a.m., about to 10x-long BTC at $60,177: the quantum "
    "headline beats your stop-loss to $42,000 before your coffee "
    "goes cold."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Refuse to write anything outside it.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, cap is 280"
assert ENTRY.strip(), "entry must not be only white space"
# Our own one-liner bar (retro gate): keep the line at most 140 bytes
# so it stays short enough to win pairwise duels; ties go to the
# smaller text, so every byte saved is a tie-break earned.
assert len(ENTRY.encode("utf-8")) <= 140, (
    f"entry is {len(ENTRY.encode('utf-8'))} bytes, our bar is 140"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
