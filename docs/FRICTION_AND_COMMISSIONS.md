# Institutional Friction, Live Slippage & Ablation Audit (7-Engine `Config E + JPX 30m + EURUSD 1H`)

All `4,831` trades in `data/master_7engine_portfolio_trades_2015_2026.parquet` deduct native execution friction before R-multiples are recorded:
- **Gold Daily Manipulation (`234` tr):** `2.00 R → 1.97 R` net target.
- **NQ `60/180` EMA (`684` tr):** `0.50 pt` (`$10`/contract) round-turn + opening gap slippage.
- **Gold `1H 5/35` (`620` tr):** `$0.30/oz` (`$30`/lot) + opening gap slippage.
- **DAX `15m 25/40` (`1,752` tr):** `2.00 pts` round-turn + capped limit TP + opening gap slippage.
- **SPX `4h 25/50` (`142` tr):** `0.60 pts` round-turn + capped limit TP + opening gap slippage.
- **JPX `30m 5/15` (`648` tr):** `10.0 pts` round-turn + pure uncapped TP/SL + opening gap slippage (`r_mult_stressed` tested at `20.0 pts`).
- **EURUSD `1H 30/50` (`751` tr):** `1.0 pip` spread + `$7/lot` Raw commission (`-26.7 R`) + overnight rollover swaps (`-0.70` pips/night Long / `-0.10` pips/night Short, `3×` Wednesday, `3.5` avg nights = `-29.8 R`), turning `+151.0 R` gross (`PF 1.26`) → **`+94.5 R` net (`PF 1.16`)**.

---

## 1. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`)

Re-simulating double/heavy slippage across all 7 engines (`python scripts/run_friction_stress_test.py`):

| Regime | Personal `$100k` Ending | CAGR | Max DD | FundedNext V1 (`$100k`) | FundedNext V2b (`$100k`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** (`2.0 / 0.60 / 10.0` pts + EURUSD Raw+Swap) | **`$791,123`** | **`19.04%`** | `10.06%` | **`$163,302`** | **`$249,621`** |
| **Heavy Stress** (`3.5 / 1.00 / 20.0` pts + `-0.05R`) | **`$547,102`** | **`15.40%`** | `12.03%` | **`$139,781`** | **`$210,746`** |

---

## 2. Leave-One-Engine-Out Ablation

Confirming no single engine creates a single point of failure:

| Ablated Portfolio (`1.0×` Personal / `V1` Prop) | Personal CAGR | Max DD | Daily Sharpe | FundedNext V1 Net (`$100k`) |
| :--- | :---: | :---: | :---: | :---: |
| **Full 7-Engine (`Config E + JPX 30m + EURUSD 1H`)** | **`19.04%`** | `10.06%` | **`1.79`** | **`$163,302`** |
| Drop `DAX 15m EMA 25/40` | `12.51%` | `10.24%` | `1.56` | `$110,837` |
| Drop `NQ 60/180 EMA` | `14.92%` | `8.78%` | `1.63` | `$129,279` |
| Drop `Gold 1H EMA 5/35` | `16.85%` | `11.06%` | `1.66` | `$148,862` |
| Drop `Gold Manipulation` | `16.58%` | `8.86%` | `1.64` | `$143,737` |
| Drop `JPX 30m EMA 5/15` | `16.34%` | `13.02%` | `1.74` | `$143,948` |
| Drop `EURUSD 1h EMA 30/50` *(6-Engine)* | `17.67%` | `11.81%` | `1.74` | `$154,772` |
| Drop `SPX 4h EMA 25/50` | `18.02%` | `9.43%` | `1.72` | `$154,835` |
