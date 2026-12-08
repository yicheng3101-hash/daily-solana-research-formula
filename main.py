"""Daily Solana Research Formula — make.fun entry.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, deterministic.
"""

import os

ENTRY = """06:00 UTC SOL DESK LOOP - rules decide, LLM narrates.
1 PULL Pyth SOL price, Birdeye OHLCV/holders, Helius whale webhooks, DexScreener new pairs, CoinGecko BTC corr.
2 SCORE z vs 30-day median: whale >=$1M, volume >=3x median, |price z| >=2.
3 GATE >=2 of 3 signals or silence - no signal, no alert.
4 ALERT P1 Telegram instantly (whale+volume); P2 digest 18:00 UTC; dedup 4h, max 3/day.
5 REGIME quiet Sunday: thresholds x1.5, digest only; violent day: 15-min pulse.
6 OPS retry 3x backoff, cache vs rate limits; data stale >10 min -> fail loud on Telegram + log; Friday self-grade."""

def main() -> None:
    # The gate refuses entries over 600 characters: fail loudly, never ship one.
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, gate allows 1-600"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
