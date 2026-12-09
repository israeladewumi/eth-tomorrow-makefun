# ETH Tomorrow — make.fun entry (v2)

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty **ETH Tomorrow: Sharpest Price Call Wins**
(`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`):
https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

`main.py` writes one ETH price call to `/output/entry.txt`. The shipped call:

> Bearish ETH tonight into Wed 19:00Z FOMC: lower highs $1,516.96, $1,465.99, $1,444.31 press $1,401.45 support; a hawkish dot plot breaks it to a $1,338 close. Invalid above $1,465.99.

## Basis

Measured on Kraken XETHZUSD at build time (2026-12-09T08:38Z, spot $1,441.58):
descending highs $1,516.96 (Dec 7) → $1,465.99 (Dec 8) → $1,444.31 (Dec 9)
pressing triple-tested support at $1,401.45. The $1,338 close is the midpoint
of two converging measured moves (route A $1,338.95, route B $1,336.91).
Invalidation at the Dec 8 high $1,465.99: reclaiming it breaks the
lower-highs sequence and kills the bearish call. Full gate evidence is in
`grade.md`.

## Run

```bash
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local mock run
```

The program validates the 1–240 character gate and the judge-brief
self-checks before writing, and is deterministic (stdlib only).

## Licence

MIT — see `LICENSE`.
