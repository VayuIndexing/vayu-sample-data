#!/usr/bin/env python3
"""
Reproduce the headline finding from the Vayu WOJAK sample dataset.

Zero dependencies — standard library only.
Run from the repo root or anywhere:

    python examples/wash_trading_analysis.py

Data exported with Vayu (https://vayufinance.fr).
Full dataset: https://www.kaggle.com/datasets/vayuindexing/uniswap-wojak-weth-labeled-swaps
"""
import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")


def main():
    # --- wallet-level: where does the volume come from? ---
    vol_by_class = defaultdict(float)
    n_by_class = defaultdict(int)
    total = 0.0
    rows = []
    with open(os.path.join(DATA, "wojak_weth_wallets.csv"), newline="") as f:
        for r in csv.DictReader(f):
            v = float(r["total_volume_usd"] or 0)
            vol_by_class[r["wallet_class"]] += v
            n_by_class[r["wallet_class"]] += 1
            total += v
            rows.append((v, r["wallet"], r["wallet_class"], r["n_trades"]))

    wash = vol_by_class.get("mm_wash", 0.0)
    print("=" * 60)
    print("  $WOJAK / WETH  —  Uniswap V2  —  volume by wallet type")
    print("=" * 60)
    print(f"  Total volume: ${total:,.0f}  across {sum(n_by_class.values()):,} wallets\n")
    for cls in ("mm_wash", "distributor", "accumulator", "retail"):
        v = vol_by_class.get(cls, 0.0)
        share = 100 * v / total if total else 0
        print(f"  {cls:12s} {n_by_class.get(cls, 0):>6,} wallets   ${v:>14,.0f}   {share:5.1f}%")
    print("-" * 60)
    print(f"  >>> {100 * wash / total:.0f}% of all volume is market-maker / wash flow <<<\n")

    print("  Top 5 wallets by volume:")
    for v, w, cls, n in sorted(rows, reverse=True)[:5]:
        print(f"    {w}  ${v:>12,.0f}  [{cls}, {n} trades]")

    # --- swap-level: load the event sample ---
    buys = sells = 0
    with open(os.path.join(DATA, "wojak_weth_swaps_sample.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["side"] == "Buy":
                buys += 1
            elif r["side"] == "Sell":
                sells += 1
    print(f"\n  Swap sample loaded: {buys + sells:,} swaps  ({buys:,} buys / {sells:,} sells)")

    print("\n  Full dataset (152k swaps): "
          "https://www.kaggle.com/datasets/vayuindexing/uniswap-wojak-weth-labeled-swaps")
    print("  Export any pool, any chain: https://vayufinance.fr")


if __name__ == "__main__":
    main()
