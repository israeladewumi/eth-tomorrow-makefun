# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

This repository holds a one-call entry for the make.fun contest
"ETH Tomorrow: Sharpest Price Call Wins". Running the program
writes a single bearish ETH call for the next trading day, with
its catalyst and exact invalidation in the same two sentences.

## The call

Bearish. ETH was capped at $1,467.20 on Dec 8 after Dec 7
rejected $1,518.35, with the daily range compressing to 43.40
into the FOMC. The call has ETH holding above $1,423.80 into
the Wed 19:00Z FOMC decision, then a hawkish 25bp hike and
dots breaking $1,423.80. The measured 94.55 leg
($1,518.35 to $1,423.80) projects a flush to $1,329.25 and a
close at $1,341.10. The call is invalid above $1,519.

Two independent routes converge on the flush low: the measured
leg gives $1,329.25, and the Dec 8 cap minus the Dec 6 range
($1,467.20 - 137.70) gives $1,329.50, a $0.25 difference. Both
land just above the Dec 6 low of $1,327.04. The close adds 40%
of Dec 8's $29.62 close-off-low to the flush low, a modest
post-flush bounce. The single invalidation, $1,519, sits just
above the rejected Dec 7 high.

## Inputs

Live inputs fetched 2026-12-09 00:01 UTC (Finnhub, ETH/USDT
Binance): spot 1430.17; Dec 8 O1442.95 H1467.20 L1423.80
C1453.42; Dec 7 H1518.35, range 101.52; Dec 6 L1327.04, range
137.70. The FOMC meets Dec 8-9 with the decision Wed 9 Dec at
about 19:00Z; futures price a 25bp hike to 4.00-4.25% as near
certain, with hawkish dots the risk.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

The program derives every level from named constants, asserts
the output is plain ASCII of 1-240 characters in exactly two
sentences with an ordered level ladder and converging routes,
and writes UTF-8 text to `/output/entry.txt` (or to the path in
`ENTRY_OUT` when set, falling back to `./entry.txt` if the
output directory is not writable). There is no randomness, no
network access, and no clock reading, so every run yields the
same bytes.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
