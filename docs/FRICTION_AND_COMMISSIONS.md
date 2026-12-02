# Institutional Friction, Live Slippage & Ablation Audit (6-Engine `Config E + JPX 30m`)

All `4,080` trades in `data/master_6engine_portfolio_trades_2015_2026.parquet` deduct native execution friction before R-multiples are recorded:
- **Gold Daily Manipulation (`234` tr):** `2.00 R → 1.97 R` net target.
- **NQ `60/180` EMA (`684` tr):** `0.50 pt` (`$10`/contract) round-turn + opening gap slippage.
- **Gold `1H 5/35` (`620` tr):** `$0.30/oz` (`$30`/lot) + opening gap slippage.
- **DAX `15m 25/40` (`1,752` tr):** `2.00 pts` round-turn + capped limit TP + opening gap slippage.
- **SPX `4h 25/50` (`142` tr):** `0.60 pts` round-turn + capped limit TP + opening gap slippage.
- **JPX `30m 5/15` (`648` tr):** `10.0 pts` round-turn + pure uncapped TP/SL + opening gap slippage (`r_mult_stressed` tested at `20.0 pts`).

---

## 1. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`)

Re-simulating double/heavy slippage across all 6 engines (`python scripts/run_friction_stress_test.py`):

| Regime | Personal `$100k` Ending | CAGR | Max DD | FundedNext V1 (`$100k`) | FundedNext V2b (`$100k`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** (`2.0 / 0.60 / 10.0` pts) | **`$689,184`** | **`17.67%`** | `11.81%` | **`$154,931`** | **`$237,632`** |
| **Heavy Stress** (`3.5 / 1.00 / 20.0` pts + `-0.05R`) | **`$500,808`** | **`14.55%`** | `13.66%` | **`$130,475`** | **`$201,434`** |

---

## 2. Leave-One-Engine-Out Ablation

Confirming no single engine creates a single point of failure:

| Ablated Portfolio (`1.0×` Personal / `V1` Prop) | Personal CAGR | Max DD | Daily Sharpe | FundedNext V1 Net (`$100k`) |
| :--- | :---: | :---: | :---: | :---: |
| **Full 6-Engine (`Config E + JPX 30m`)** | **`17.67%`** | `11.81%` | **`1.74`** | **`$154,931`** |
| Drop `DAX 15m EMA 25/40` | `11.22%` | `12.41%` | `1.50` | `$102,616` |
| Drop `NQ 60/180 EMA` | `13.59%` | `9.84%` | `1.58` | `$118,742` |
| Drop `Gold 1H EMA 5/35` | `15.51%` | `11.54%` | `1.60` | `$137,935` |
| Drop `Gold Manipulation` | `15.23%` | `10.71%` | `1.58` | `$132,965` |
| Drop `JPX 30m EMA 5/15` *(5-Eng Config E)* | `15.00%` | `12.42%` | `1.69` | `$131,583` |
| Drop `SPX 4h EMA 25/50` | `16.66%` | `11.18%` | `1.66` | `$146,134` |
