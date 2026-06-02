# Vayu — Sample DEX Pool Dataset 📊

A free, **labeled** sample of on-chain DEX trade data — so you can see exactly what
[**Vayu**](https://vayufinance.fr) exports from any liquidity pool.

This repo contains a real sample from the **WOJAK/WETH Uniswap V2** pool on Ethereum:
swap-level events, plus heuristic wash-trading / wallet labels.

## ⚡ Try it in 10 seconds (zero dependencies)

```bash
git clone https://github.com/VayuIndexing/vayu-sample-data
cd vayu-sample-data
python examples/wash_trading_analysis.py
```

Output: **~44% of the pool's $82.7M volume comes from balanced two-sided wallets** —
the market-maker / wash-trading signature. The raw data lets you prove it yourself.

## 📁 What's inside

| File | Rows | Description |
|---|---|---|
| `data/wojak_weth_swaps_sample.csv` | ~10,000 | Swap-level events, evenly sampled from 152,487 |
| `data/wojak_weth_wallets.csv` | 18,816 | Every wallet, classified (`mm_wash` / `distributor` / `accumulator` / `retail`) |
| `examples/wash_trading_analysis.py` | — | Runnable, standard-library only |

### Swap columns
`block_number, timestamp, datetime_utc, tx_hash, log_index, side, trader,
token_amount_wojak, weth_amount, volume_usd, price_usd, price_impact,
reserve_wojak, reserve_weth, eth_price_usd, trader_class, is_mm_wash`

### Labels (⚠️ weak supervision — not ground truth)
Heuristic / rule-based. A wallet is `mm_wash` if it has **≥ 20 trades, ≥ $4k volume,
and buys ≈ sells** (balance ratio ≥ 0.6). Ideal for weak/semi-supervised learning —
refining these labels is itself a valid task.

## 🧠 Good for
Wash-trading detection · wallet classification · anomaly / MEV detection ·
volume forecasting · order-flow feature engineering.

## 📦 Full dataset (152,487 swaps)
On Kaggle → **https://www.kaggle.com/datasets/vayuindexing/uniswap-wojak-weth-labeled-swaps**

## 🔧 Want data for *any* pool?
This is one pool. **Vayu** reconstructs every swap, mint & burn — tick-level — from
**any** Uniswap or PancakeSwap pool (V2 / V3 / V4), across many chains, as a CSV in one click.

👉 **https://vayufinance.fr**

## License
Code (examples): **MIT**. Data: public Ethereum on-chain events; labels under **CC BY-SA 4.0**.
