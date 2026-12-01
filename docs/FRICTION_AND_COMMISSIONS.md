# Institutional Friction, Live Slippage & Ablation Audit (`Config E`)

All `3,432` trades in `data/master_5engine_portfolio_trades_2015_2026.parquet` deduct native execution friction before R-multiples are recorded:
- **Gold Daily Manipulation (`234` tr):** `2.00 R → 1.97 R` net target.
- **NQ `60/180` EMA (`684` tr):** `0.50 pt` (`$10`/contract) round-turn + opening gap slippage.
- **Gold `1H 5/35` (`620` tr):** `$0.30/oz` (`$30`/lot) + opening gap slippage.
- **DAX `15m 25/40` (`1,752` tr):** `2.00 pts` round-turn + capped limit TP + opening gap slippage.
- **SPX `4h 25/50` (`142` tr):** `0.60 pts` round-turn + capped limit TP + opening gap slippage.

---

## 1. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `Core -0.05R`)

Re-simulating DAX at `3.50 pts` (`+75%` spread), SPX at `1.00 pt` (`+67%` spread), and cutting `-0.05 R` extra slippage from every NQ/Gold trade (`python scripts/run_friction_stress_test.py`):

| Regime | Personal `$100k` Ending | CAGR | Max DD | FundedNext V1 (`$100k`) | FundedNext V2b (`$100k`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** (`2.0 / 0.60` pts) | **`$525,065`** | **`15.00%`** | `12.42%` | **`$131,583`** | **`$206,338`** |
| **Heavy Stress** (`3.5 / 1.00` pts + `-0.05R`) | **`$411,772`** | **`12.67%`** | `13.99%` | **`$114,699`** | **`$177,197`** |

---

## 2. Leave-One-Engine-Out Ablation

Confirming no single engine creates a single point of failure:

| Ablated Portfolio (`1.0×` Personal / `V1` Prop) | Personal CAGR | Max DD | Daily Sharpe | FundedNext V1 Net (`$100k`) |
| :--- | :---: | :---: | :---: | :---: |
| **Full 5-Engine Config E** | **`15.00%`** | `12.42%` | **`1.69`** | **`$131,583`** |
| Drop `DAX 15m EMA 25/40` | `8.70%` | `9.69%` | `1.49` | `$76,632` |
| Drop `NQ 60/180 EMA` | `11.02%` | `9.27%` | `1.51` | `$96,126` |
| Drop `Gold 1H EMA 5/35` | `12.89%` | `11.56%` | `1.54` | `$116,646` |
| Drop `Gold Manipulation` | `12.62%` | `12.09%` | `1.51` | `$111,713` |
| Drop `SPX 4h EMA 25/50` | `14.01%` | `12.08%` | `1.60` | `$123,576` |
