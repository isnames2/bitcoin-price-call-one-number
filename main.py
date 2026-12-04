#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to /output/entry.txt:
one definite BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind that number.

Pure Python standard library, no network access. The forecast text is
fixed in this file, so every run writes byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin $50,700 at 21:00 WIB on 5 Dec 2026. "
    "BTC fell from ~$61,100 on 1 Dec to ~$51,160, down 3.1% in 24h; "
    "$50,000 is the 24h low. "
    "Momentum stays down, but $50,000 has held, so expect a drift lower, "
    "not a break. "
    "A rebound above $53,000 changes the call."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
