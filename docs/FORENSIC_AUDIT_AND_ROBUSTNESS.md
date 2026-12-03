# Forensic Audit, Overfitting Stress Tests & Darwinex Zero Benchmark (10-Engine)

All results below reflect the **10-Engine (`5,907` trades, `2015-01-01 → 2026-11-13`)** dataset (`python scripts/run_forensic_robustness_audit.py`), plus continuous 1-hour open floating equity checks (`task-7046`).

---

## 1. Continuous Hourly Open Floating Equity & FundedNext `-$5,000` Floating Audit (`5,907` Trades)

Marking all concurrent open positions across all **10 engines (`XAUUSD` D1+H1+H1 MR, `NQ` M15+H4 MR, `DE40` M15, `SPX500` H4+H4 MR, `JPXJPY` M30, `EURUSD` H1)** hour-by-hour including worst intra-hour MAE via bar `Low`/`High` (`2015–Nov 2026`):
- **`V1` Safe Base (`2.5× P1 / 2.0× P2 → 1.00× Funded`):** Worst intra-day floating drop = **`-$4,688`** (`-$4,073` P1, `-$2,699` Funded), **`0/0` blows across all 12 years** (`$132,414` continuous 1h net, `65` checks).
- **`V2b-FloatSafe` (`2.25× P1 / 2.0× P2 → 1.50× Funded`) ★:** Worst intra-day floating drop across all 12 years = **`-$4,688`** (`-$4,273` P1, `-$4,049` Funded, `0` P1 eval fails) — safely clearing FundedNext's `-$5,000` floating daily loss rule (`$168,792` continuous 1h net, `79` checks, `2/0` blows vs `3/0` on `8-Engine`).

---

## 2. Out-of-Sample Consistency, Loss Streaks & Outlier Removal (`5,907` Trades)

- **Losing Streaks & Underwater Pain:** `NQ 60/180` (`36` max loss streak), `DAX 15m` (`31`), `JPX 30m` (`28`), `Gold 1H EMA` (`27`), `EURUSD 1h` (`15`), `Gold 1h BB MR` (`15`), `NQ 4h BB MR` (`14`), `Gold Manip` (`10`), `SPX 4h BB MR` (`10`), `SPX 4h EMA` (`9`); longest combined `1.0×` underwater stretch = **`393` calendar days** (`2022-03-31 → 2023-04-28`, down from `420` days on `8-Engine`).
- **Home-Run Outlier Removal (`1.0×` Personal):**
  - Full Portfolio: **`$1,089,953`** (`22.30%` CAGR, `DD -10.81%`, `Sharpe 1.99`)
  - Deleting Top `10` wins: **`$931,961`** (`20.70%` CAGR, `DD -10.81%`, `Sharpe 1.88`)
  - Deleting Top `20` wins: **`$803,107`** (`19.19%` CAGR, `DD -10.81%`, `Sharpe 1.79`)
  - Deleting Top `40` wins: **`$596,440`** (`16.24%` CAGR, `DD -13.35%`, `Sharpe 1.57`)
  - Deleting Top `60` wins: **`$443,039`** (`13.37%` CAGR, `DD -13.35%`, `Sharpe 1.34`)
- **Chronological OOS Consistency (`1.0×` Personal):**
  - `IS (2015–2020)` (`2,767` tr): **`19.81%` CAGR** | `-8.40%` DD | Sharpe `1.84`
  - `OOS1 (2021–2024)` (`2,166` tr): **`19.58%` CAGR** | `-10.81%` DD | Sharpe `1.76`
  - `Forward (2025–2026)` (`974` tr): **`36.83%` CAGR** | **`-4.60%` DD** | Sharpe **`2.99`**

---

## 3. Darwinex Zero & `ThalesResearch (THA)` Comparison (`1.0×` & `1.5×`)

| Darwinex Metric | `ThalesResearch` (`THA`, Live `2015–Jan 2025`) | **Ours 10-Eng `1.0× Base`** | **Ours 10-Eng `1.5× Mildly Risky`** |
| :--- | :---: | :---: | :---: |
| **Total Return / Max DD** | `+821.48%` / `-15.11%` | **`+989.95%`** (`22.30%` CAGR) / **`-10.81%`** | **`+3,352.96%`** (`34.78%` CAGR) / **`-15.90%`** |
| **Empirical `95%` Monthly VaR (`Curr` / `1y Range`)** | `3.38%` (`0.71%–21.29%`) | **`2.75%`** (`2.01%` / `0.98%–4.52%`) | **`4.11%`** (`3.02%` / `1.48%–6.73%`) |
| **Darwinex `6.5%` VaR Scale Multiplier** | `~1.9×` | **`~2.37×`** | **`~1.58×`** |
| **Avg Daily / Weekly / Monthly (Active)** | `±0.64%` / `±1.77%` / `±4.93%` | **`±0.50%`** / `±1.12%` / `±2.83%` | **`±0.76%`** / `±1.69%` / `±4.26%` |
| **Worst Day / Week / Month** | `-10.05%` / `-13.27%` / `-8.80%` | **`-1.82%`** / **`-2.74%`** / **`-6.24%`** | **`-2.72%`** / **`-4.09%`** / **`-9.22%`** |
| **Positive Months (`143` mos)** | — | **`98 / 143` (`68.5%`)** | **`98 / 143` (`68.5%`)** |

![Darwinex Comparison Tearsheet](../artifacts/darwinex_comparison_tearsheet.png)

---

## 4. Full-Portfolio Overfitting Audit (`191` Portfolios: Local Jitter, Coin-Flips & Monkeys)

Executed via `python scripts/run_10engine_overfitting_monkey_audit.py` across all 10 engines (`2015–Nov 2026`, full spread, commission, swaps, and gap slippage):
- **Trade Expectancy Significance (`N = 5,907`):** Mean `+0.2759 R/trade` (`SE = 0.0376`), **`t = 7.34`**, **`p = 1.21e-13`**; `1,000`-path random trade-order shuffle Max DD Med **`-9.31%`** (`P95 = -13.80%`, `P99 = -15.83%`, `100% > $100k`).
- **Trend (`7`) vs. Mean Reversion (`3`) Diversification:** Monthly return correlation = **`+0.058`** (orthogonal). In red Trend months (`-1.85%/mo` avg), the `3` MR engines averaged **`+0.21%/mo`**.

| Experiment (`2015–Nov 2026`, `10-Engine`) | `% Profitable` | Pers `1.0×` Med (`P10 → P90`) | Med CAGR / Max DD / Sharpe | Prop `V2b-FloatSafe` Med (`P10 → P90`) |
| :--- | :---: | :---: | :---: | :---: |
| **Master `10-Engine` (Exact)** | `100%` | **`$1,089,953`** | **`22.30%`** / `-10.81%` / **`1.99`** | **`$280,882`** |
| **Fast Simulator `10-Engine` (Exact)** | `100%` | **`$1,098,665`** | **`22.32%`** / `-10.31%` / **`2.01`** | **`$282,722`** |
| **Test A — Local Jitter Around Actual Rules (`40×`)** | **`100.0%` (`40/40`)** | **`$467,540`** (`$389k → $588k`) | **`13.84%`** / `-11.56%` / **`1.37`** (`Max 1.65`) | **`$187,632`** (`$168k → $208k`) |
| **Test C — Random Params on Same Structure (`50×`)** | **`98.0%` (`49/50`)** | `$203,686` (`$129k → $306k`) | `6.18%` / `-16.89%` / `0.69` (`Max 1.22`) | `$98,123` (`$54k → $140k`) |
| **Test B — `50/50` Coin-Flip Entries @ Exact Freq/SL/TP (`50×`)** | **`18.0%` (`9/50`)** | **`$67,430`** (`$50k → $104k`) | **`-3.26%`** / `-41.23%` / **`-0.35`** (`Max 0.24`) | `$16,235` (`-$1.9k → $44k`) |
| **Test D — Blind Monkeys Random TF/Dir/Algo/Params (`50×`)** | **`28.0%` (`14/50`)** | **`$69,031`** (`$7.8k → $131k`) | **`-3.07%`** / `-45.52%` / **`-0.31`** (`Max 1.00`) | `$14,826` (`-$21k → $60k`) |

- **Empirical Overfitting Verdict:** `0 / 150` Coin-Flip, Same-Structure Random, or Blind Monkey portfolios matched our `10-Engine` Sharpe or Equity (`p = 0.0196`, beats `100%` of placebos), while `100%` of Local Jitters (`40/40`) remained strongly profitable (`$389k–$721k`). However, because exact rules (`22.3%` CAGR / `$1.09M`) outperform the `40×` local jitter median (`13.84%` CAGR / `$467.5k` / Prop `$187.6k`), conservative forward live budgeting should anchor expectations near the **`14%–16%` CAGR (`~$185k–$210k` V2b Prop)** jitter plateau band.

![10-Engine Overfitting & Monkey Audit](../artifacts/10engine_overfitting_monkey_audit.png)
