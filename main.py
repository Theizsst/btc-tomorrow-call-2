"""BTC Tomorrow: The Sharpest One-Line Call — entry program.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price for tomorrow (11 Dec 2026) plus the single catalyst behind it.
Gate: UTF-8 text, 1 to 160 characters, one sentence, no hedging.

Market anchor (10 Dec 2026, ~10:00 WIB, public exchange data):
BTC near $48,900, holding just under the $50,000 level it reclaimed
after the Fed's 25bp hike to 4.00-4.25% on 9 Dec. The hike was
priced in; the dot plot still points to two more hikes in 2027.
Spot BTC ETFs took in $632M across 7-8 Dec, the biggest two-day
inflow in over a month. The next trigger is the US November CPI
print, due today at 8:30 a.m. ET: a soft print reprices the 2027
rate path lower and is the cleanest route to a close above the
$51,570 realized-price level.
"""

import os

# One sentence, exact close, one catalyst, no hedge.
CALL = (
    "Tomorrow BTC closes at $52,000 as a soft November CPI print "
    "forces a dovish 2027 rate-path repricing and buyers reclaim "
    "the $51,570 realized-price level."
)

MAX_CHARS = 160


def build_call() -> str:
    text = " ".join(CALL.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"call is {len(text)} characters, gate is 1-{MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("call must be exactly one sentence")
    if "$52,000" not in text or "CPI" not in text:
        raise ValueError("call needs its exact price level and its catalyst")
    return text


def main() -> None:
    text = build_call()
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
