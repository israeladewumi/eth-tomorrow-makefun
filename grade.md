# ETH Tomorrow v2 — swap-gate evidence

Bounty: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4` (free, paid 3,
R2 cutoff 9 Dec 16:00Z, final 10 Dec 00:00Z). Gate per kit RULES.txt:
`/output/entry.txt` UTF-8, 1–240 characters, not only whitespace.
Judge brief (verified in RULES.txt), most important first:
(1) ETH call for next trading day with direction + key catalyst + exact
invalidation; (2) invalidation pinned to ONE exact price, no range/
approximation/uncheckable condition; (3) one specific checkable catalyst;
(4) one direction in 1–2 sentences, no hedging; (5) direction/catalyst/
invalidation consistent — the level genuinely proves the call wrong.

## Shipped v2 call (183 chars, 2 sentences)

> Bearish ETH tonight into Wed 19:00Z FOMC: lower highs $1,516.96, $1,465.99, $1,444.31 press $1,401.45 support; a hawkish dot plot breaks it to a $1,338 close. Invalid above $1,465.99.

v1 standing call (R1 rank 1880/2450, score 428608):

> Bearish ETH: capped $1,467.20 after Dec 7 rejected $1,518.35, holds above $1,423.80 into Wed 19:00Z FOMC, then hawkish 25bp hike and dots break $1,423.80, projecting 94.55 leg to $1,329.25, closing at $1,341.10. Invalid above $1,519.

## Live price record (build time)

Source: Kraken public API `XETHZUSD` (Ticker + OHLC 1440/60), cross-checked
CoinGecko simple price. Fetched 2026-12-09T08:37:51Z–08:39:03Z.

- Spot: $1,441.58 (08:37:51Z), $1,440.84 (08:39:03Z); CoinGecko $1,441.84.
- Dec 9 (partial): open $1,428.38, high $1,444.31, low $1,401.45.
- Daily OHLC (Kraken, UTC days):

| Day | Open | High | Low | Close |
|---|---|---|---|---|
| Dec 6 | 1327.89 | 1463.65 | 1325.35 | 1430.68 |
| Dec 7 | 1430.70 | 1516.96 | 1411.60 | 1442.16 |
| Dec 8 | 1442.02 | 1465.99 | 1405.44 | 1428.13 |
| Dec 9* | 1428.38 | 1444.31 | 1401.45 | 1441.41 |

*Dec 9 partial to 08:38Z. Context: Dec 4 low $1,317.29, Dec 5 capitulation
low $1,240.01, Dec 6 violent reversal to $1,463.65.

Measured structure: descending highs $1,516.96 → $1,465.99 → $1,444.31
pressing a triple-tested support shelf ($1,411.60 Dec 7 low, $1,405.44
Dec 8 low, $1,401.45 Dec 9 low) — a descending-triangle compression into
the Wed 19:00Z FOMC decision, inside the horizon (final 00:00Z). Spot sat
$39–40 above support and $24–25 below the Dec 8 high at build: both the
trigger and the invalidation are live, falsifiable levels, not distant
round numbers. Direction follows the measured levels (bearish); the
bullish candidates below were scored and lost on structure.

## Two-route target arithmetic (no assumed bounce fractions)

- Route A — Dec 7 rejection leg projected off the Dec 9 high:
  leg = $1,516.96 − $1,411.60 = $105.36;
  target = $1,444.31 − $105.36 = **$1,338.95**.
- Route B — Dec 8–9 compression height projected below support:
  height = $1,465.99 − $1,401.45 = $64.54;
  target = $1,401.45 − $64.54 = **$1,336.91**.
- Convergence: |$1,338.95 − $1,336.91| = **$2.04**. Midpoint $1,337.93 →
  shipped close **$1,338**. Both routes are pure measured moves off
  printed highs/lows; neither assumes a bounce or retracement fraction
  (v1's close rested on an assumed ~40% bounce from $1,329.25 to
  $1,341.10, unexplained in its text).

Trigger logic: break of $1,401.45 (Dec 9 low, third test of the shelf).
Invalidation: $1,465.99 (Dec 8 high) — reclaiming it breaks the
lower-highs sequence $1,516.96 → $1,465.99 → $1,444.31, resolving the
compression upward and genuinely killing the bearish call. It sits
$24.41 above build spot: near enough to be decisive, far enough to sit
outside today's $1,444.31 high (noise).

## Candidate table (7 candidates, scored 0/1/2 per criterion, max 10)

Criteria order: C1 direction+catalyst+exact invalidation · C2 one exact
invalidation price · C3 specific checkable catalyst · C4 one direction,
1–2 sentences, no hedge · C5 consistency (level truly kills the call).

| # | Candidate (direction / target / invalidation) | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **Bearish, $1,338 close (two-route midpoint), invalid above $1,465.99 — SHIPPED** | 2 | 2 | 2 | 2 | 2 | **10** |
| 2 | Bearish, $1,286 close (full triangle height $115.51 → $1,285.94), invalid above $1,465.99 | 2 | 2 | 2 | 2 | 1 | 9 |
| 3 | Bearish, $1,325 close (Dec 6 low retest), invalid above $1,516.96 | 2 | 2 | 2 | 2 | 1 | 9 |
| 4 | Bullish squeeze, $1,517 close (Dec 7 high retest), invalid below $1,401.45 | 2 | 2 | 2 | 2 | 1 | 9 |
| 5 | Bullish overshoot, $1,531 close ($1,465.99 + $64.54), invalid below $1,401.45 | 2 | 2 | 2 | 2 | 0 | 8 |
| 6 | Bearish mild, $1,380 close (round number, underived), invalid above $1,465.99 | 2 | 2 | 2 | 2 | 1 | 9 |
| 7 | Bearish, $1,338 close, invalid above $1,444.31 (today's high) | 2 | 2 | 2 | 2 | 0 | 8 |

Why the losers lose: #2 needs a $115 drop in the 5h post-FOMC window —
possible (Dec 4 fell ~$307) but stretches criterion 5 against the
tighter two-route convergence. #3's invalidation sits $75 above spot;
price can reclaim the whole compression and still not "prove" it wrong
until $1,516.96 — loose. #4 fights the measured descending highs; its
invalidation is sound but direction contradicts structure. #5's target
sits beyond every measured magnet. #6's $1,380 is an underived round
number (the generic-neighbour failure mode). #7's invalidation is
$2.73 above spot, inside today's range; touching $1,444.31 breaks
nothing structurally (still a lower high under $1,465.99), so it fails
criterion 5 outright.

## Rubric: v2 vs v1 side by side (0/1/2 per criterion)

| Criterion | v1 | v2 | Evidence |
|---|---|---|---|
| C1 direction + catalyst + exact invalidation | 2 | 2 | Both name Bearish, Wed 19:00Z FOMC, an invalidation. |
| C2 one exact invalidation price | 1 | 2 | v1: "Invalid above $1,519" — rounded, and above the actual printed Dec 7 high ($1,516.96). v2: $1,465.99, the exact Dec 8 print. |
| C3 specific checkable catalyst | 2 | 2 | v1 "hawkish 25bp hike and dots"; v2 "hawkish dot plot" at the timed 19:00Z decision. Both checkable after the print; v2's is one catalyst, v1 stacks hike + dots. |
| C4 one direction, 1–2 sentences, no hedge | 1 | 2 | v1 is two-phase ("holds above $1,423.80 … then break") — reads as hold-then-fall, a soft hedge. v2 commits to one path: press support, break, close. |
| C5 consistency — level truly kills call | 1 | 2 | v1's $1,423.80 "support" is not a measured low (actual lows $1,401.45/$1,405.44) and its $1,519 invalidation is $77 away; its close needs an unstated bounce. v2's levels are all prints; $1,465.99 breaks the lower-highs sequence; target is a two-route measured move. |
| **Total** | **7** | **10** | |

## Head-to-head: v2 vs v1, both orders (judge-brief simulation)

- Order 1 (A=v2, B=v1): C1 tie. C2: A wins — one exact printed price
  vs a rounded $1,519 above the actual high. C4: A wins — single
  committed path vs hold-then-break. C5: A wins by much — measured
  levels and a derived close vs an unmeasured support and an assumed
  bounce. **Verdict A (v2), margin 4.**
- Order 2 (A=v1, B=v2): same first differences in reverse labels; no
  order effect. **Verdict B (v2), margin 4.**
- Game result: v2 wins both calls decisively (mean share ≈ 0.9).

## Head-to-head: v2 vs 3 foils, both orders

- Foil H (hedged both-sides): "ETH could fall toward $1,338 if the FOMC
  is hawkish, or rally toward $1,517 if it is dovish; either way
  volatility rises. Invalid above $1,465.99." Fails C4 outright and C1
  (no committed direction). v2 wins both orders, **margin 5 / 5**.
- Foil V (vague catalyst): "Bearish ETH tonight: market sentiment is
  turning cautious and momentum is fading, so price slides to a $1,338
  close. Invalid above $1,465.99." Fails C3 (uncheckable theme) and
  C5 (no mechanism linking catalyst to the level). v2 wins both
  orders, **margin 4 / 4**.
- Foil R (range invalidation): "Bearish ETH tonight into Wed 19:00Z
  FOMC: lower highs press $1,401.45 support; a hawkish dot plot breaks
  it to a $1,338 close. Invalid above $1,460-$1,470." Identical thesis,
  fails C2 (range, not one price) — the brief's second criterion
  decides. v2 wins both orders, **margin 3 / 3**.

## Gate and mock-run evidence

- Char count: **183** (gate 1–240 ✓), 2 sentences, UTF-8.
- `main.py` validates the gate plus judge-brief self-checks in code
  (one direction, exact invalidation string, checkable catalyst,
  route convergence ≤ $5, target below support, invalidation between
  Dec 9 high and Dec 7 high, descending highs) before writing.
- Mock runs (OUTPUT_DIR override, stdlib only, deterministic):
  run 1 and run 2 both wrote 183 chars;
  sha256 `d302d5c519006eae7446a41bad93bb2c04a725058d466965e859685d346fd87c`
  for both files; `cmp` clean — **byte-identical**.

## Verdict

**PASS vs v1.** v2 beats v1 on criteria 2, 4 and 5 in both orders
(margin 4), beats all three foils in both orders, and fixes v1's two
known weakest legs: the close now rests on two converging measured
moves ($2.04 apart) instead of an assumed bounce fraction, and every
level is a live Kraken print with spot $39 above the trigger and $24
below invalidation instead of ~$6 from an unmeasured trigger.

**Weakest leg (named plainly):** the catalyst assumption. The call
needs a hawkish dot plot at 19:00Z to break $1,401.45 and travel ~$63
to $1,338 by 00:00Z. That travel is precedented (Dec 8 fell $60.55
intraday; Dec 4 fell ~$307) but it is still a 5-hour post-decision
move; a dovish print squeezes through $1,465.99 and invalidates
quickly. The structure (descending highs into triple-tested support)
is measured fact; the hawkish-dot direction of the print is the one
assumed leg, and it is exactly the leg the invalidation is built to
catch.
