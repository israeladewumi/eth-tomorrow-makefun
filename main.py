"""ETH Tomorrow v2 entry: sharpest one-to-two sentence ETH price call.

Build-time market structure (Kraken XETHZUSD, fetched 2026-12-09T08:38Z):
descending highs 1516.96 (Dec 7) -> 1465.99 (Dec 8) -> 1444.31 (Dec 9)
pressing triple-tested support at 1401.45 (Dec 9 low; Dec 8 low 1405.44).
Spot at build: 1441.58. Catalyst inside the horizon: Wed 19:00Z FOMC.
"""

import os
import sys

# Measured levels from Kraken daily/hourly OHLC, Dec 6-9 2026.
DEC7_HIGH = 1516.96   # rejection high
DEC7_LOW = 1411.60
DEC8_HIGH = 1465.99
DEC9_HIGH = 1444.31
SUPPORT = 1401.45     # Dec 9 low, triple-tested shelf (Dec 8 low 1405.44)

# Two converging measured-move routes to the close target:
# Route A: Dec 7 rejection leg (1516.96 - 1411.60 = 105.36) off Dec 9 high.
ROUTE_A = DEC9_HIGH - (DEC7_HIGH - DEC7_LOW)          # 1338.95
# Route B: Dec 8-9 compression height (1465.99 - 1401.45 = 64.54) below support.
ROUTE_B = SUPPORT - (DEC8_HIGH - SUPPORT)             # 1336.91
TARGET = round((ROUTE_A + ROUTE_B) / 2)               # 1338

CALL = (
    "Bearish ETH tonight into Wed 19:00Z FOMC: lower highs $1,516.96, "
    "$1,465.99, $1,444.31 press $1,401.45 support; a hawkish dot plot "
    "breaks it to a $1,338 close. Invalid above $1,465.99."
)

INVALIDATION = DEC8_HIGH  # reclaiming the Dec 8 high breaks the lower-highs sequence


def validate_gate(text):
    """Sealed gate: UTF-8 text of 1 to 240 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 240):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def count_sentences(text):
    """Count sentences by terminators, ignoring decimal points in prices."""
    import re

    parts = [p for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p]
    return len(parts)


def validate_call(text):
    """Judge-brief self-checks: one direction, one catalyst, one exact level."""
    checks = {
        "gate_1_240_chars": validate_gate(text),
        "two_sentences_max": 1 <= count_sentences(text) <= 2,
        "one_direction": ("Bearish" in text) != ("Bullish" in text),
        "exact_invalidation": "Invalid above $1,465.99." in text,
        "checkable_catalyst": "19:00Z FOMC" in text and "dot plot" in text,
        "routes_converge": abs(ROUTE_A - ROUTE_B) <= 5.0,
        "target_matches_routes": abs(TARGET - ROUTE_A) <= 5.0,
        # Consistency: target below support; invalidation above spot build
        # level and below the Dec 7 rejection high, so reaching it breaks
        # the lower-highs sequence and genuinely kills the bearish call.
        "target_below_support": TARGET < SUPPORT,
        "invalidation_kills_thesis": DEC9_HIGH < INVALIDATION < DEC7_HIGH,
        "lower_highs_descend": DEC7_HIGH > DEC8_HIGH > DEC9_HIGH,
    }
    return checks


def main():
    checks = validate_call(CALL)
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print(f"self-check failed: {failed}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL)
    print(f"wrote {out_path}: {len(CALL)} chars")
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
