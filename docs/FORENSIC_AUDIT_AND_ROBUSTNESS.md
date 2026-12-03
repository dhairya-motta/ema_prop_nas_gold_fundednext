# Forensic Audit, Overfitting Stress Tests & Darwinex Zero Benchmark (7-Engine `Config E + JPX 30m + EURUSD 1H`)

All results below reflect the **7-Engine (`Config E + JPX 30m 5/15 10RR + EURUSD 1h 30/50 4RR`, `4,831` trades, `2015-01-01 → 2026-11-13`)** dataset (`python scripts/run_forensic_robustness_audit.py`), plus continuous 1h open floating checks (`task-6544`).

---

## 1. Continuous Hourly Open Floating Equity & FundedNext `-$5,000` Floating Audit (`4,831` Trades)

Marking all concurrent open positions across all **7 engines (`XAUUSD`, `NQ`, `DE40`, `SPX500`, `JPXJPY`, `EURUSD`)** hour-by-hour including worst intra-hour MAE via bar `Low`/`High` (`2015–Nov 2026`):
- **`V2b-FloatSafe` (`2.25× P1 / 2.0× P2 → 1.50× Funded`) ★:** Worst intra-day floating drop across all 12 years = **`-$4,327`** (`-$4,273` P1, `-$3,561` Funded) — safely clearing FundedNext's `-$5,000` floating daily loss rule (`$158,058` continuous 1h net).

---

## 2. Out-of-Sample Consistency, Loss Streaks & Outlier Removal (`4,831` Trades)

- **Losing Streaks & Underwater Pain:** `NQ 60/180` (`36` max loss streak), `DAX 15m` (`31`), `JPX 30m` (`28`), `Gold 1H` (`27`), `EURUSD 1h` (`15`), `Gold Manip` (`10`), `SPX 4h` (`9`); longest combined `1.0×` underwater stretch = **`420` calendar days** (`2022-03-31 → 2023-05-25`, down from `425d` on 6-Engine and `511d` on 5-Engine).
- **Home-Run Outlier Removal (`1.0×` Personal):**
  - Full Portfolio: **`$791,123`** (`19.04%` CAGR, `DD -10.06%`, `Sharpe 1.79`)
  - Deleting Top `10` wins: **`$676,447`** (`17.48%` CAGR, `DD -10.28%`, `Sharpe 1.68`)
  - Deleting Top `20` wins: **`$582,921`** (`16.02%` CAGR, `DD -10.28%`, `Sharpe 1.58`)
  - Deleting Top `40` wins: **`$432,915`** (`13.14%` CAGR, `DD -12.58%`, `Sharpe 1.35`)
  - Deleting Top `60` wins: **`$321,572`** (`10.34%` CAGR, `DD -12.58%`, `Sharpe 1.11`)
- **Chronological OOS Consistency (`1.0×` Personal):**
  - `IS (2015–2020)` (`2,206` tr): **`17.18%` CAGR** | `-8.89%` DD | Sharpe `1.69`
  - `OOS1 (2021–2024)` (`1,825` tr): **`16.79%` CAGR** | `-10.06%` DD | Sharpe `1.58`
  - `Forward (2025–2026)` (`800` tr): **`30.21%` CAGR** | **`-4.32%` DD** | Sharpe **`2.63`**

---

## 3. Darwinex Zero & `ThalesResearch (THA)` Comparison (`1.0×` & `1.5×`)

| Darwinex Metric | `ThalesResearch` (`THA`, Live `2015–Jan 2025`) | **Ours 7-Eng `1.0× Base`** | **Ours 7-Eng `1.5× Mildly Risky`** |
| :--- | :---: | :---: | :---: |
| **Total Return / Max DD** | `+821.48%` / `-15.11%` | **`+691.12%`** (`19.04%` CAGR) / **`-10.06%`** | **`+2,041.15%`** (`29.46%` CAGR) / **`-14.83%`** |
| **Empirical `95%` Monthly VaR (`Curr` / `1y Range`)** | `3.38%` (`0.71%–21.29%`) | **`2.83%`** (`2.07%` / `0.98%–4.58%`) | **`4.23%`** (`3.11%` / `1.48%–6.80%`) |
| **Darwinex `6.5%` VaR Scale Multiplier** | `~1.9×` | **`~2.29×`** | **`~1.54×`** |
| **Avg Daily / Weekly / Monthly (Active)** | `±0.64%` / `±1.77%` / `±4.93%` | **`±0.50%`** / `±1.06%` / `±2.68%` | **`±0.76%`** / `±1.60%` / `±4.03%` |
| **Worst Day / Week / Month** | `-10.05%` / `-13.27%` / `-8.80%` | **`-1.49%`** / **`-2.66%`** / **`-6.22%`** | **`-2.22%`** / **`-3.97%`** / **`-9.20%`** |
| **Positive Months (`143` mos)** | — | **`97 / 143` (`67.8%`)** | **`97 / 143` (`67.8%`)** |

![Darwinex Comparison Tearsheet](../artifacts/darwinex_comparison_tearsheet.png)
