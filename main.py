"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. The gate requires
UTF-8 text of 1 to 180 characters, not only whitespace, so the program
checks its own output against that gate before writing it.

The call (priced 2026-12-09 ~00:45 UTC, SOL ~$60.00, up ~1% on the day
after a -18% week; recent daily lows $58.58, $58.94, $56.49, $53.02):
the bounce off $58.58 is fading, so the $58 shelf breaks and prints a
fresh marginal low before buyers step in.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 180

ENTRY = "$58.35: SOL's bounce off $58.58 is fading after a -18% week, so the $58 shelf breaks before buyers step in."


def main():
    text = ENTRY.strip()
    if not text or not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry fails the 1-180 character gate: %d characters" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
