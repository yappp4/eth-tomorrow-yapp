#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins ($3) — make.fun entry.

Writes a single short ETH forecast for the next day to /output/entry.txt:
one price call, the thesis behind it, and the level at which the idea is
wrong. Judge rewards the sharper argument, a specific mechanism and a
checkable invalidation level — not the call that happens to land closest.

Market snapshot at build time (CoinGecko, 2026-12-05 ~17:06 UTC):
ETH $1,317 (-15.1% in 24h), BTC $43,347 (-14.3% in 24h).
A market-wide leveraged flush, not an ETH-specific break.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "ETH call for tomorrow: $1,380-$1,440.\n"
    "\n"
    "Thesis: today's -15% flush to ~$1,317 was forced deleveraging, not "
    "spot conviction selling. Perpetual liquidations and margin calls sell "
    "mechanically into falling prices, so the move overstates real supply; "
    "once the cascade clears, the sellers are exhausted. BTC fell -14% on "
    "the same day, so the flush was market-wide leverage being reset, not "
    "an ETH-specific break — which leaves dip buyers and short-covering as "
    "the marginal flow, and the first reclaim target is the $1,400 shelf "
    "where the breakdown began.\n"
    "\n"
    "Invalidation: an hourly close below $1,250. Fresh lows would mean the "
    "cascade is still running and no capitulation has happened — the bounce "
    "thesis is wrong.\n"
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
