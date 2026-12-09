"""ETH Tomorrow sharpest price call, challenger v2.

Bounty: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
Gate: write UTF-8 text of 1-240 chars to /output/entry.txt, in
one or two sentences, stating a direction, one catalyst and one
exact invalidation level.

Derivation (live inputs fetched 2026-12-09 08:32:44-08:32:46 UTC,
Kraken public ETH/USD ticker and OHLC):
- Lower highs into the FOMC: Dec 7 H1516.96, Dec 8 H1465.99,
  Dec 9 so far H1444.31. Lower lows: 1411.60, 1405.44, 1401.45.
  Daily ranges contract: Dec 6 138.30, Dec 7 105.36, Dec 8 60.55,
  Dec 9 so far 42.86 (partial day, still compressing).
- Spot at fetch: 1441.77, only 2.54 under today's cap 1444.31
  and 24.22 under the Dec 8 high, so the cap is live, not stale.
- Route A, flush: today's low minus yesterday's full range,
  1401.45 - 60.55 = 1340.90.
- Route B, flush: today's cap minus the Dec 7 range,
  1444.31 - 105.36 = 1338.95. The routes agree to 1.95 and both
  hold above the Dec 6 low 1325.35.
- Close: the flush plus Dec 7's observed close-off-low
  (1442.16 - 1411.60 = 30.56) gives 1371.46. Independently,
  Dec 8 VWAP minus the Dec 8 range, 1432.29 - 60.55 = 1371.74,
  agrees to 0.28. No assumed bounce fraction is used; Dec 8's
  smaller close-off-low 22.69 would close at 1363.59 instead.
- Invalidation is one exact price, 1465.99, the Dec 8 high:
  reclaiming it breaks the lower-high sequence and proves the
  bearish call wrong, 24.22 (1.68%) above spot.

Weakest leg: the flush needs a Dec 7-sized range day (105.36)
on the FOMC print. A Dec 8-sized range (60.55) from spot stalls
near 1381.22, above both the flush and the close.
"""

import os

# Live inputs fetched at build time (2026-12-09 08:32 UTC, Kraken).
SPOT = 1441.77
DEC9_HIGH = 1444.31
DEC9_LOW = 1401.45
DEC8_HIGH = 1465.99
DEC8_LOW = 1405.44
DEC8_CLOSE = 1428.13
DEC8_VWAP = 1432.29
DEC7_HIGH = 1516.96
DEC7_LOW = 1411.60
DEC7_CLOSE = 1442.16
DEC6_LOW = 1325.35
DEC6_RANGE = 138.30
INVALIDATION = 1465.99

DEC7_RANGE = round(DEC7_HIGH - DEC7_LOW, 2)
DEC8_RANGE = round(DEC8_HIGH - DEC8_LOW, 2)
DEC9_RANGE = round(DEC9_HIGH - DEC9_LOW, 2)
FLUSH_LOW = round(DEC9_LOW - DEC8_RANGE, 2)
FLUSH_ROUTE_B = round(DEC9_HIGH - DEC7_RANGE, 2)
DEC7_BOUNCE = round(DEC7_CLOSE - DEC7_LOW, 2)
CLOSE_ESTIMATE = round(FLUSH_LOW + DEC7_BOUNCE, 2)
CLOSE_ROUTE_B = round(DEC8_VWAP - DEC8_RANGE, 2)


def money(value):
    return f"${value:,.2f}"


def build_entry():
    parts = [
        "Bearish ETH tomorrow: capped ",
        money(DEC9_HIGH),
        " below Dec 8 high ",
        money(DEC8_HIGH),
        ", Wed 19:00Z FOMC 25bp hike and hawkish dots break ",
        money(DEC9_LOW),
        ", projecting ",
        money(DEC9_LOW),
        "-",
        money(DEC8_RANGE),
        "=",
        money(FLUSH_LOW),
        " flush, closing ",
        money(CLOSE_ESTIMATE),
        ". Invalid above ",
        money(INVALIDATION),
        ".",
    ]
    return "".join(parts)


def main():
    entry = build_entry()
    assert entry.isascii(), "entry must be plain ASCII"
    assert 1 <= len(entry) <= 240, f"entry length {len(entry)} outside gate"
    ladder = [DEC6_LOW, FLUSH_LOW, CLOSE_ESTIMATE, DEC9_LOW, SPOT, DEC9_HIGH, INVALIDATION, DEC7_HIGH]
    assert ladder == sorted(ladder), f"level ladder out of order: {ladder}"
    assert abs(FLUSH_ROUTE_B - FLUSH_LOW) <= 2.00, f"flush routes diverge: {FLUSH_ROUTE_B} vs {FLUSH_LOW}"
    assert abs(CLOSE_ROUTE_B - CLOSE_ESTIMATE) <= 0.50, f"close routes diverge: {CLOSE_ROUTE_B} vs {CLOSE_ESTIMATE}"
    # The compression and lower-high premises are load-bearing, so
    # both are asserted, not just described. Dec 9's range is a
    # partial-day figure at fetch time.
    assert DEC9_RANGE < DEC8_RANGE < DEC7_RANGE < DEC6_RANGE, "ranges no longer contract into the FOMC"
    assert DEC9_HIGH < DEC8_HIGH < DEC7_HIGH, "lower-high sequence broken"
    assert DEC9_LOW < DEC8_LOW < DEC7_LOW, "lower-low sequence broken"
    assert entry.count(". ") == 1 and entry.endswith("."), "entry must be exactly two sentences"
    assert entry.count("Invalid above $1,465.99.") == 1, "exactly one exact invalidation required"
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
