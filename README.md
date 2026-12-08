# daily-solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yicheng3101-hash/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yicheng3101-hash/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun: a practical AI workflow formula that automates daily Solana market research and alerting — named sources, an ordered daily loop, a 2-of-3 signal gate, tiered Telegram alerts with dedup, a quiet-Sunday regime, and a fail-loud ops layer. The formula is 583 characters, inside the 600-character gate.

## The formula

> 06:00 UTC SOL DESK LOOP — rules decide, LLM narrates. 1 PULL Pyth SOL price, Birdeye OHLCV/holders, Helius whale webhooks, DexScreener new pairs, CoinGecko BTC corr. 2 SCORE z vs 30-day median: whale ≥$1M, volume ≥3x median, |price z| ≥2. 3 GATE ≥2 of 3 signals or silence. 4 ALERT P1 Telegram instantly (whale+volume); P2 digest 18:00 UTC; dedup 4h, max 3/day. 5 REGIME quiet Sunday: thresholds ×1.5, digest only; violent day: 15-min pulse. 6 OPS retry 3x backoff, cache vs rate limits; data stale >10 min → fail loud; Friday self-grade.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=yicheng-ong&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
