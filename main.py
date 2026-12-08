"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The gate requires UTF-8 text of 1 to 180 characters, not only whitespace,
so the program validates its own output against that gate before writing.

Pricing basis (SOL near $60.00 at 2026-12-09 ~00:45 UTC, up ~1% on the day
after a -18% week; recent daily lows $58.58, $58.94, $56.49, $53.02):
the bounce off the $58.58 low is fading, so the $58 shelf breaks and
prints a fresh marginal low before buyers step in.
"""

import os
import re

MIN_CHARS = 1
MAX_CHARS = 180

# The judge's first criterion: a line missing the price loses to any entry
# that calls a price with a reason, so the self-check also refuses a line
# that names no dollar amount.
PRICE_RE = re.compile(r"\$\d+(?:\.\d+)?")

ENTRY = "$58.35: SOL's bounce off $58.58 is fading after a -18% week, so the $58 shelf breaks before buyers step in."


def gate_ok(text):
    """True when text passes the entry gate: 1-180 chars, not only
    whitespace, and naming one specific price in USD."""
    return (
        bool(text.strip())
        and MIN_CHARS <= len(text) <= MAX_CHARS
        and PRICE_RE.search(text) is not None
    )


def main():
    text = ENTRY.strip()
    if not gate_ok(text):
        raise SystemExit(
            "entry fails the 1-180 character gate: %d chars" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
