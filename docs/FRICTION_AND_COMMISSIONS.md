# Institutional Friction, Live Slippage & Ablation Audit (10-Engine)

All `5,907` trades in `data/master_10engine_portfolio_trades_2015_2026.parquet` deduct native execution friction before R-multiples are recorded:
- **Gold Daily Manipulation (`234` tr):** `2.00 R → 1.97 R` net target.
- **NQ `60/180` EMA (`684` tr):** `0.50 pt` (`$10`/contract) round-turn + opening gap slippage.
- **Gold `1H 5/35` (`620` tr):** `$0.30/oz` (`$30`/lot) + opening gap slippage.
- **DAX `15m 25/40` (`1,752` tr):** `2.00 pts` round-turn + capped limit TP + opening gap slippage.
- **SPX `4h 25/50` (`142` tr):** `0.60 pts` round-turn + capped limit TP + opening gap slippage.
- **JPX `30m 5/15` (`648` tr):** `10.0 pts` round-turn + pure uncapped TP/SL + opening gap slippage (`r_mult_stressed` tested at `20.0 pts`).
- **EURUSD `1H 30/50` (`751` tr):** `1.0 pip` spread + `$7/lot` Raw commission (`-26.7 R`) + overnight rollover swaps (`-0.70p/nt` Long / `-0.10p/nt` Short, `3×` Wed, `3.5` avg nights = `-29.8 R`).
- **NQ `4H` BB `25/2.5` + `ADX<25` (`205` tr):** `0.50 pt` round-turn + opening gap slippage (`-0.05 R` extra stress tested in `r_mult_stressed`).
- **Gold `1H` BB `30/1.75` + `SMA200` (`554` tr):** `$0.30/oz` round-turn (`$0.60/oz` stressed) + opening gap slippage.
- **SPX `4H` BB `30/2.50` Both (`317` tr):** `0.60 pt` round-turn (`1.00 pt` stressed) + opening gap slippage.

---

## 1. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `XAU $0.60`, `Core -0.05R`)

Re-simulating double/heavy slippage across all 10 engines (`python scripts/run_friction_stress_test.py`):

| Regime | Personal `$100k` Ending | CAGR | Max DD | FundedNext V1 (`$100k`) | FundedNext V2b (`$100k`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** (`2.0 / 0.60 / 10.0` pts + EURUSD Raw+Swap) | **`$1,089,953`** | **`22.30%`** | `10.81%` | **`$191,294`** | **`$294,525`** |
| **Heavy Stress** (`3.5 / 1.00 / 20.0` pts + `$0.60` + `-0.05R`) | **`$722,604`** | **`18.14%`** | `12.99%` | **`$159,624`** | **`$246,909`** |

---

## 2. Leave-One-Engine-Out Ablation

Confirming no single engine creates a single point of failure:

| Ablated Portfolio (`1.0×` Personal / `V1` Prop) | Personal CAGR | Max DD | Daily Sharpe | FundedNext V1 Net (`$100k`) |
| :--- | :---: | :---: | :---: | :---: |
| **Full 10-Engine (`Config E + 3× Mean Reversion`)** | **`22.30%`** | `10.81%` | **`1.99`** | **`$191,294`** |
| Drop `DAX 15m EMA 25/40` | `15.59%` | `10.11%` | `1.79` | `$135,853` |
| Drop `NQ 60/180 EMA` | `18.06%` | `9.91%` | `1.85` | `$154,909` |
| Drop `JPX 30m EMA 5/15` | `19.53%` | `8.72%` | `1.96` | `$167,516` |
| Drop `Gold Manipulation` | `19.77%` | `9.75%` | `1.85` | `$169,559` |
| Drop `Gold 1H EMA 5/35` | `20.05%` | `10.44%` | `1.88` | `$171,866` |
| Drop `EURUSD 1h EMA 30/50` | `20.89%` | `12.69%` | `1.95` | `$180,909` |
| Drop `Gold 1h BB30 K1.75 SMA200 3RR` | `20.91%` | `11.31%` | `1.92` | `$179,030` |
| Drop `NQ 4h BB25 ADX25 3RR` | `21.01%` | `10.67%` | `1.90` | `$181,514` |
| Drop `SPX 4h EMA 25/50` | `21.25%` | `10.18%` | `1.91` | `$179,396` |
| Drop `SPX 4h BB30 K2.50 Both 2RR` | `21.70%` | `10.12%` | `1.95` | `$183,521` |
