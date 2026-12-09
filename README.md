# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/israeladewumi/eth-tomorrow-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)



A make.fun bounty entry: one sharp ETH price call for tomorrow, at most 240 characters, built from live Kraken ETH/USD data fetched 2026-12-09T08:32Z (spot 1441.77).

## The call

> Bearish ETH tomorrow: capped $1,444.31 below Dec 8 high $1,465.99, Wed 19:00Z FOMC 25bp hike and hawkish dots break $1,401.45, projecting $1,401.45-$60.55=$1,340.90 flush, closing $1,371.46. Invalid above $1,465.99.

## Why this call

Lower highs and lower lows with contracting daily ranges (138.30, 105.36, 60.55) into tonight's 19:00Z FOMC. The flush target is derived two ways that agree to 1.95 (today's low minus Dec 8's range; today's high minus Dec 7's range), and the close two ways that agree to 0.28, with no assumed bounce fraction. Invalidation is the Dec 8 high itself: reclaiming it breaks the lower-high thesis. The first entry's trigger premise was already broken live, so this call replaces it on fresh numbers.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` and prints it. The program asserts the 240-character gate, the price ladder, and the route convergence before writing.

## License

MIT. See `LICENSE`.
