"""ETH Tomorrow sharpest price call.

Bounty: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
Gate: write UTF-8 text of 1-240 chars to /output/entry.txt.

Derivation (live inputs fetched 2026-12-09 00:01 UTC, Finnhub
ETH/USDT Binance, supplied by the coordinator):
- Dec 7 rejected 1518.35; Dec 8 capped at 1467.20 with its range
  compressed to 43.4, a contraction into the FOMC.
- Route A, measured leg: 1518.35 -> 1423.80 is 94.55, so a break
  of 1423.80 projects 1423.80 - 94.55 = 1329.25.
- Route B, capped-high repeat: 1467.20 minus the Dec 6 range
  137.70 = 1329.50. The routes agree to 0.25, and both land just
  above the Dec 6 low 1327.04, which is why this projection is
  used instead of the single-route 1365.68 (cap minus Dec 7 range).
- Close: the flush low plus 40% of Dec 8's close-off-low
  (1453.42 - 1423.80 = 29.62) gives 1341.10, a modest post-flush
  bounce rather than a full recovery.
- Invalidation is one exact price, 1519, just above the rejected
  Dec 7 high 1518.35.

Revision note: the first draft said "closing 1341" with no cents
and no preposition; it now reads "closing at $1,341.10" so every
level in the line carries the same two-decimal exactness, and a
sentence-count assert was added so a later edit cannot drift
past the judge's two-sentence limit.
"""

import os

# Live inputs fetched at build time (2026-12-09 00:01 UTC).
SPOT = 1430.17
DEC8_HIGH = 1467.20
DEC8_LOW = 1423.80
DEC8_CLOSE = 1453.42
DEC8_RANGE = 43.40
DEC7_HIGH = 1518.35
DEC7_RANGE = 101.52
DEC6_LOW = 1327.04
DEC6_RANGE = 137.70
BOUNCE_FRACTION = 0.40
INVALIDATION = 1519

LEG = round(DEC7_HIGH - DEC8_LOW, 2)
TARGET_LOW = round(DEC8_LOW - LEG, 2)
ROUTE_B = round(DEC8_HIGH - DEC6_RANGE, 2)
CLOSE_ESTIMATE = round(TARGET_LOW + BOUNCE_FRACTION * (DEC8_CLOSE - DEC8_LOW), 2)


def money(value):
    return f"${value:,.2f}"


def build_entry():
    parts = [
        "Bearish ETH: capped ",
        money(DEC8_HIGH),
        " after Dec 7 rejected ",
        money(DEC7_HIGH),
        ", holds above ",
        money(DEC8_LOW),
        " into Wed 19:00Z FOMC, then hawkish 25bp hike and dots break ",
        money(DEC8_LOW),
        ", projecting ",
        f"{LEG:.2f}",
        " leg to ",
        money(TARGET_LOW),
        ", closing at ",
        money(CLOSE_ESTIMATE),
        ". Invalid above $1,519.",
    ]
    return "".join(parts)


def main():
    entry = build_entry()
    assert entry.isascii(), "entry must be plain ASCII"
    assert 1 <= len(entry) <= 240, f"entry length {len(entry)} outside gate"
    ladder = [DEC6_LOW, TARGET_LOW, CLOSE_ESTIMATE, DEC8_LOW, SPOT, DEC8_HIGH, DEC7_HIGH, INVALIDATION]
    assert ladder == sorted(ladder), f"level ladder out of order: {ladder}"
    assert abs(ROUTE_B - TARGET_LOW) <= 0.50, f"routes diverge: {ROUTE_B} vs {TARGET_LOW}"
    # The contraction premise and the two-sentence judge limit are
    # load-bearing, so both are asserted, not just described.
    assert DEC8_RANGE < DEC7_RANGE < DEC6_RANGE, "ranges no longer contract into the FOMC"
    assert entry.count(". ") == 1 and entry.endswith("."), "entry must be exactly two sentences"
    assert entry.count("Invalid above $1,519.") == 1, "exactly one exact invalidation required"
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(entry)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as fh:
            fh.write(entry)


if __name__ == "__main__":
    main()
