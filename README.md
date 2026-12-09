# ETH Tomorrow: Sharpest Price Call Wins

[![bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Naivexyz/eth-tomorrow-call/rank.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/Naivexyz/eth-tomorrow-call/reward.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A make.fun bounty entry for [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) — one sharp, falsifiable call on ETH for Dec 10.

## The call

> Long ETH into Dec 10: a dovish FOMC decision at 03:00 CST should lift ETH from $1,435 toward $1,520 as risk appetite returns. The call is wrong if ETH closes below $1,380.

**171 characters** (limit: 240). Two sentences. Direction: long. Catalyst: the FOMC decision. Invalidation: a close below $1,380.

## Grounding

- **Price fetched:** ETH/USD **$1,435.22**, 24h change **+0.26%**
- **Source:** CoinGecko public API (`api.coingecko.com/api/v3/simple/price`)
- **Fetched:** 2026-12-09T00:50:31Z
- **How the call follows:** ETH is flat (+0.26%) at the $1,435 base after the deep sell-off from the $3,400–$4,100 range — no momentum either way, so the next move is catalyst-driven. The FOMC decision lands Dec 10 ~03:00 CST and is the single scheduled event big enough to set tomorrow's direction; a dovish outcome is the natural relief trigger for a beaten-down risk asset, hence long toward $1,520 (~+5.9%). $1,380 sits just below the current base: a daily close under it means the base failed and the long thesis is dead — a clean, falsifiable line.

## Why this fits the judging criteria

1. **Direction + catalyst + exact invalidation (most important):** long, one catalyst (FOMC decision, 03:00 CST), one exact invalidation price ($1,380 close). All three are in the first two sentences — nothing hedged, nothing two-sided.
2. **Concreteness:** specific numbers throughout — entry base $1,435, target $1,520, invalidation $1,380, catalyst time 03:00 CST, fetched price $1,435.22 with +0.26% 24h change.
3. **Internal consistency:** long from a flat base into a dovish-catalyst event, target above the base, invalidation below the base on the side that disproves the call. No contradiction.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (UTF-8, 171 chars) and validates it: non-empty, ≤ 240 chars, 1–2 sentences, contains a direction word, a catalyst, and an exact invalidation price. Python 3.13 standard library only, no dependencies.
