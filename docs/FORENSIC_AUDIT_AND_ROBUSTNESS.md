# Forensic Audit, Overfitting Stress Tests & Darwinex Zero Benchmark (6-Engine `Config E + JPX 30m`)

All results below reflect the **6-Engine (`Config E + JPX 30m 5/15 10RR`, `4,080` trades, `2015-01-02 → 2026-11-13`)** dataset (`python scripts/run_forensic_robustness_audit.py`), plus the underlying `5`-engine strict code/HAC audit (`3,432` trades).

---

## 1. Continuous Hourly Open Floating Equity & FundedNext `-$5,000` Floating Audit (`4,080` Trades)

Marking all concurrent open positions across all **6 engines (`XAUUSD`, `NQ`, `DE40`, `SPX500`, `JPXJPY`)** hour-by-hour including worst intra-hour MAE via bar `Low`/`High` (`2015–Nov 2026`):
- **`V2b-FloatSafe` (`2.25× P1 / 2.0× P2 → 1.50× Funded`) ★:** Worst intra-day floating drop across all 12 years = **`-$4,327`** (`-$4,273` P1, `-$3,633` Funded, `0` eval fails) — safely clearing FundedNext's `-$5,000` floating daily loss rule.
- **`2.00× P1 / 2.0× P2 → 1.50× Funded`:** Worst Phase 1 floating drop = **`-$3,798`** (`0` P1 fails).
- **`3.00× P1 / 2.5× P2 → 1.50× Funded` (`ClosedRef`):** Spikes to **`-$5,117`** (`-$5,048` P1, `4` eval fails) against `-$5,000` floating loss.

---

## 2. Out-of-Sample Consistency, Loss Streaks & Outlier Removal (`4,080` Trades)

- **Losing Streaks & Underwater Pain:** `NQ 60/180` (`36` max loss streak), `DAX 15m` (`31`), `JPX 30m` (`28`), `Gold 1H` (`27`), `Gold Manip` (`10`), `SPX 4h` (`9`); longest combined `1.0×` underwater stretch = **`425` calendar days** (`2022-03-31 → 2023-05-31`, improved from `511` days on 5-Engine).
- **Home-Run Outlier Removal (`1.0×` Personal):**
  - Full Portfolio: **`$689,184`** (`17.67%` CAGR, `DD -11.81%`, `Sharpe 1.74`)
  - Deleting Top `10` wins: **`$589,285`** (`16.13%` CAGR, `DD -11.81%`, `Sharpe 1.63`)
  - Deleting Top `20` wins: **`$507,810`** (`14.68%` CAGR, `DD -11.81%`, `Sharpe 1.51`)
  - Deleting Top `40` wins: **`$377,133`** (`11.84%` CAGR, `DD -14.40%`, `Sharpe 1.28`)
- **Chronological OOS Consistency (`1.0×` Personal):**
  - `IS (2015–2020)` (`1,823` tr): **`15.95%` CAGR** | `-8.26%` DD | Sharpe `1.64`
  - `OOS1 (2021–2024)` (`1,569` tr): **`15.61%` CAGR** | `-11.81%` DD | Sharpe `1.53`
  - `Forward (2025–2026)` (`688` tr): **`27.91%` CAGR** | **`-4.82%` DD** | Sharpe **`2.59`**

---

## 3. Darwinex Zero & `ThalesResearch (THA)` Comparison (`1.0×` & `1.5×`)

| Darwinex Metric | `ThalesResearch` (`THA`, Live `2015–Jan 2025`) | **Ours 6-Eng `1.0× Base`** | **Ours 6-Eng `1.5× Mildly Risky`** |
| :--- | :---: | :---: | :---: |
| **Total Return / Max DD** | `+821.48%` / `-15.11%` | **`+589.18%`** (`17.67%` CAGR) / **`-11.81%`** | **`+1,645.90%`** (`27.26%` CAGR) / **`-17.32%`** |
| **Empirical `95%` Monthly VaR (`Curr` / `1y Range`)** | `3.38%` (`0.71%–21.29%`) | **`2.92%`** (`2.29%` / `0.86%–4.75%`) | **`4.36%`** (`3.43%` / `1.31%–7.05%`) |
| **Darwinex `6.5%` VaR Scale Multiplier** | `~1.9×` | **`~2.23×`** | **`~1.49×`** |
| **Avg Daily / Weekly / Monthly (Active)** | `±0.64%` / `±1.77%` / `±4.93%` | **`±0.50%`** / `±1.04%` / `±2.58%` | **`±0.75%`** / `±1.55%` / `±3.88%` |
| **Worst Day / Week / Month** | `-10.05%` / `-13.27%` / `-8.80%` | **`-1.32%`** / **`-2.92%`** / **`-5.89%`** | **`-1.98%`** / **`-4.36%`** / **`-8.71%`** |
| **Positive Months (`143` mos)** | — | **`96 / 143` (`67.1%`)** | **`96 / 143` (`67.1%`)** |

- **Key Darwinex Zero Rule:** Targets & `15%` performance fees apply to the **VaR-normalized DARWIN quote (`3.25%–6.5%` monthly VaR)**, not raw MT5 leverage. Trading `4.0×` simply gets scaled *down* (`~0.63×`) by Darwinex's Risk Engine while hurting Risk Stability (`Rs`). Use **`1.0× Base`** (`34:1` Return/DD, easily clearing DarwinIA Gold's `> 2.5:1` ratio) for free Silver/Gold allocations rather than buying high-upfront permanent allocations (`€500`–`€995`) for low `15%` cashflow compared to FundedNext (`80%` split).

![Darwinex Comparison Tearsheet](../artifacts/darwinex_comparison_tearsheet.png)
