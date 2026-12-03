# Forensic Audit, Overfitting Stress Tests & Darwinex Zero Benchmark (8-Engine)

All results below reflect the **8-Engine (`5,036` trades, `2015-01-01 → 2026-11-13`)** dataset (`python scripts/run_forensic_robustness_audit.py`), plus continuous 1-hour open floating equity checks (`task-6782`).

---

## 1. Continuous Hourly Open Floating Equity & FundedNext `-$5,000` Floating Audit (`5,036` Trades)

Marking all concurrent open positions across all **8 engines (`XAUUSD`, `NQ Trend + NQ MR`, `DE40`, `SPX500`, `JPXJPY`, `EURUSD`)** hour-by-hour including worst intra-hour MAE via bar `Low`/`High` (`2015–Nov 2026`):
- **`V2b-FloatSafe` (`2.25× P1 / 2.0× P2 → 1.50× Funded`) ★:** Worst intra-day floating drop across all 12 years = **`-$4,317`** (`-$4,273` P1, `-$3,561` Funded, `0` P1 eval fails) — safely clearing FundedNext's `-$5,000` floating daily loss rule (`$157,636` continuous 1h net, `3/0` blows).

---

## 2. Out-of-Sample Consistency, Loss Streaks & Outlier Removal (`5,036` Trades)

- **Losing Streaks & Underwater Pain:** `NQ 60/180` (`36` max loss streak), `DAX 15m` (`31`), `JPX 30m` (`28`), `Gold 1H` (`27`), `EURUSD 1h` (`15`), `NQ 4h BB MR` (`14`), `Gold Manip` (`10`), `SPX 4h` (`9`); longest combined `1.0×` underwater stretch = **`420` calendar days** (`2022-03-31 → 2023-05-25`).
- **Home-Run Outlier Removal (`1.0×` Personal):**
  - Full Portfolio: **`$897,060`** (`20.31%` CAGR, `DD -10.62%`, `Sharpe 1.88`)
  - Deleting Top `10` wins: **`$767,028`** (`18.73%` CAGR, `DD -10.62%`, `Sharpe 1.78`)
  - Deleting Top `20` wins: **`$660,978`** (`17.25%` CAGR, `DD -10.62%`, `Sharpe 1.67`)
  - Deleting Top `40` wins: **`$490,886`** (`14.35%` CAGR, `DD -13.24%`, `Sharpe 1.45`)
  - Deleting Top `60` wins: **`$364,633`** (`11.52%` CAGR, `DD -13.24%`, `Sharpe 1.21`)
- **Chronological OOS Consistency (`1.0×` Personal):**
  - `IS (2015–2020)` (`2,313` tr): **`18.56%` CAGR** | `-8.19%` DD | Sharpe `1.79`
  - `OOS1 (2021–2024)` (`1,890` tr): **`17.43%` CAGR** | `-10.62%` DD | Sharpe `1.63`
  - `Forward (2025–2026)` (`833` tr): **`32.57%` CAGR** | **`-4.18%` DD** | Sharpe **`2.80`**

---

## 3. Darwinex Zero & `ThalesResearch (THA)` Comparison (`1.0×` & `1.5×`)

| Darwinex Metric | `ThalesResearch` (`THA`, Live `2015–Jan 2025`) | **Ours 8-Eng `1.0× Base`** | **Ours 8-Eng `1.5× Mildly Risky`** |
| :--- | :---: | :---: | :---: |
| **Total Return / Max DD** | `+821.48%` / `-15.11%` | **`+797.06%`** (`20.31%` CAGR) / **`-10.62%`** | **`+2,483.60%`** (`31.53%` CAGR) / **`-15.66%`** |
| **Empirical `95%` Monthly VaR (`Curr` / `1y Range`)** | `3.38%` (`0.71%–21.29%`) | **`2.64%`** (`1.92%` / `0.97%–4.70%`) | **`3.96%`** (`2.88%` / `1.48%–6.97%`) |
| **Darwinex `6.5%` VaR Scale Multiplier** | `~1.9×` | **`~2.46×`** | **`~1.64×`** |
| **Avg Daily / Weekly / Monthly (Active)** | `±0.64%` / `±1.77%` / `±4.93%` | **`±0.50%`** / `±1.07%` / `±2.71%` | **`±0.75%`** / `±1.61%` / `±4.09%` |
| **Worst Day / Week / Month** | `-10.05%` / `-13.27%` / `-8.80%` | **`-1.64%`** / **`-2.66%`** / **`-6.22%`** | **`-2.45%`** / **`-3.97%`** / **`-9.20%`** |
| **Positive Months (`143` mos)** | — | **`96 / 143` (`67.1%`)** | **`96 / 143` (`67.1%`)** |

![Darwinex Comparison Tearsheet](../artifacts/darwinex_comparison_tearsheet.png)
