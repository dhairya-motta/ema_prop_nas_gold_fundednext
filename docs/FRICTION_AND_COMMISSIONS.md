# Institutional Friction, Live Slippage & Ablation Audit (8-Engine)

All `5,036` trades in `data/master_8engine_portfolio_trades_2015_2026.parquet` deduct native execution friction before R-multiples are recorded:
- **Gold Daily Manipulation (`234` tr):** `2.00 R → 1.97 R` net target.
- **NQ `60/180` EMA (`684` tr):** `0.50 pt` (`$10`/contract) round-turn + opening gap slippage.
- **Gold `1H 5/35` (`620` tr):** `$0.30/oz` (`$30`/lot) + opening gap slippage.
- **DAX `15m 25/40` (`1,752` tr):** `2.00 pts` round-turn + capped limit TP + opening gap slippage.
- **SPX `4h 25/50` (`142` tr):** `0.60 pts` round-turn + capped limit TP + opening gap slippage.
- **JPX `30m 5/15` (`648` tr):** `10.0 pts` round-turn + pure uncapped TP/SL + opening gap slippage (`r_mult_stressed` tested at `20.0 pts`).
- **EURUSD `1H 30/50` (`751` tr):** `1.0 pip` spread + `$7/lot` Raw commission (`-26.7 R`) + overnight rollover swaps (`-0.70p/nt` Long / `-0.10p/nt` Short, `3×` Wed, `3.5` avg nights = `-29.8 R`).
- **NQ `4H` BB `25/2.5` + `ADX<25` (`205` tr):** `0.50 pt` round-turn + opening gap slippage (`-0.05 R` extra stress tested in `r_mult_stressed`).

---

## 1. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`)

Re-simulating double/heavy slippage across all 8 engines (`python scripts/run_friction_stress_test.py`):

| Regime | Personal `$100k` Ending | CAGR | Max DD | FundedNext V1 (`$100k`) | FundedNext V2b (`$100k`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** (`2.0 / 0.60 / 10.0` pts + EURUSD Raw+Swap) | **`$897,060`** | **`20.31%`** | `10.62%` | **`$175,034`** | **`$265,338`** |
| **Heavy Stress** (`3.5 / 1.00 / 20.0` pts + `-0.05R`) | **`$610,904`** | **`16.48%`** | `12.78%` | **`$145,876`** | **`$222,147`** |

---

## 2. Leave-One-Engine-Out Ablation

Confirming no single engine creates a single point of failure:

| Ablated Portfolio (`1.0×` Personal / `V1` Prop) | Personal CAGR | Max DD | Daily Sharpe | FundedNext V1 Net (`$100k`) |
| :--- | :---: | :---: | :---: | :---: |
| **Full 8-Engine (`Config E + Mean Reversion`)** | **`20.31%`** | `10.62%` | **`1.88`** | **`$175,034`** |
| Drop `DAX 15m EMA 25/40` | `13.71%` | `11.05%` | `1.68` | `$122,817` |
| Drop `NQ 60/180 EMA` | `16.14%` | `9.19%` | `1.74` | `$138,549` |
| Drop `Gold 1H EMA 5/35` | `18.10%` | `10.54%` | `1.76` | `$156,044` |
| Drop `Gold Manipulation` | `17.82%` | `9.32%` | `1.73` | `$153,943` |
| Drop `JPX 30m EMA 5/15` | `17.58%` | `9.30%` | `1.84` | `$151,427` |
| Drop `EURUSD 1h EMA 30/50` | `18.92%` | `12.48%` | `1.84` | `$163,287` |
| Drop `NQ 4h BB25 ADX25 3RR` *(7-Engine)* | `19.04%` | `10.06%` | `1.79` | `$163,302` |
| Drop `SPX 4h EMA 25/50` | `19.28%` | `9.83%` | `1.81` | `$164,703` |
