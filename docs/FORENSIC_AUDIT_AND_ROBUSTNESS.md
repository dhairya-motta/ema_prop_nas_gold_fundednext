# Forensic Audit, Overfitting Stress Tests & Darwinex Zero Benchmark (`Config E`)

All results below are independently verified across the `3,432`-trade archive (`2015-01-02 → 2026-11-13`) and underlying raw `1m / 15m / 1h / 4h` OHLC feeds (`python scripts/run_forensic_robustness_audit.py`).

---

## 1. Strict Code-Level Execution & Reconciliation Audit (`3,432 / 3,432` Trades)

| Audit Check | Raw Finding | Strict Impact | Verdict |
| :--- | :--- | :--- | :---: |
| **Trade Ledger Reconciliation** | `3,432` observed == `3,432` expected (`GM 234`, `NQ 684`, `G1H 620`, `DAX 1,752`, `SPX 142`) | Exact match | **PASS** |
| **Same-Bar `SL & TP` Collisions (EMA)** | `0` overlaps across `NQ 15m`, `Gold 1H`, `DAX 15m`, and `SPX 4h` (`3,198` trades) | Zero intra-bar ambiguity | **PASS** |
| **`Gold Daily` (`234` tr) `15m` Execution** | `2` fill-bar SL hits missed by `.iloc[1:]`; `0` post-fill collisions; `43` bare-touch fills (`<$0.20`) | Strict SL+gap+cost = `+67.98 R` (`PF 1.50`); Queue-filtered (`N=191`) = `PF 1.53` | **PASS** |
| **`Gold 1H` (`620` tr) `400h` Timeouts** | `29` timeouts (`4.7%`); replacing original `0.0 R` placeholder with true MTM `Close[400]` | `+148.85 R → +188.54 R` (`+39.69 R` higher) | **PASS** *(Conservative)* |
| **`NQ 60/180` (`684` tr) TP-Gap Windfalls** | Only `11` positive gaps above TP (`+5.50 R` total) | Strictly capped TP = `+280.67 R` vs `+286.18 R` | **PASS** |
| **Combined Strict Reconciled Portfolio** | True `Gold 1H` MTM timeout + strictly capped `NQ` TP (`1.0×` Personal) | **`$545,870–$552,717`** (`15.38%–15.50%` CAGR, DD `11.82%–11.94%`) | **PASS** |

---

## 2. Continuous Hourly Open Floating Equity & FundedNext `-$5,000` Floating Audit

Marking all concurrent open positions hour-by-hour (including worst intra-hour MAE via bar `Low`/`High`) proves:
- **Personal `1.0× Base`:** Closed DD **`-11.94%`** vs Hourly Floating Close **`-11.96%`** vs Worst Intra-Hour MAE **`-11.97%`** (`0.03%` diff). Max concurrent open trades = `6` (`99th pct = 4`), max combined SL risk @ `1.0×` = `1.30%`.
- **Personal `1.5× Mildly Risky`:** Closed DD **`-17.45%`** vs Worst Intra-Hour MAE **`-17.50%`**.
- **FundedNext Daily Floating Loss (`-$5,000` Limit):**
  - Worst `1.0×` intra-day floating drops over 12 years: `2015-05-26 (-$2,062)`, `2019-07-31 (-$2,018)`, `2024-08-01 (-$1,934)`, `2015-12-16 (-$1,924)`.
  - **`3.0× P1` (`V2b Ref`)** spikes to **`-$5,398..-$6,187`** on those tail days, causing `3` floating eval fails in stateful hourly simulation (`$142,496` net).
  - **`2.25× P1 / 2.0× P2 → 1.50× Funded` (`V2b-FloatSafe` ★)** caps worst Phase 1 floating drop at **`-$4,092..-$4,124`** and Funded (`1.50×`) at **`-$3,027`**, earning **more** continuous-floating cash (**`$145,719–$147,124`** per `$100k`) with fewer resets (`1` eval fail; `0` eval fails at `2.0× / 2.0× → 1.50×`).

---

## 3. Pure Alpha Statistical Validation (`HAC Newey-West`, Bootstrap & OOS)

Regressing `1.0×` daily portfolio returns against `XAU`, `NQ`, `DAX`, `SPX` + `21d Market Momentum` + `21d Market Volatility`:
- **Variance Explained (`R²`):** **`0.0108 – 0.0171`** (`98.3%–98.9%` orthogonal to underlying market direction).
- **Newey-West HAC Alpha:** **`+13.63%/yr` (`HAC lags=5: t = +2.71`, `lags=21: t = +2.68`)** on raw portfolio (`+14.00%/yr`, `t = +2.79, p = 0.00521` on strict reconciled `3,074` days).
- **Rolling `36`-Month Windows (`109` windows):** **`74.3%`** positive alpha (`Median +15.69%/yr`).
- **`2,000`-Path 21d Block Bootstrap Alpha:** Median **`+13.04%/yr`** (`P5..P95: +4.26% .. +22.10%`), **`P(Alpha > 0) = 99.40%`**.
- **Chronological OOS Consistency (`1.0×` Personal):**
  - `IS (2015–2020)`: `13.71%` CAGR (`13.91%` strict) | `-12.42%` DD | Sharpe `1.61`
  - `OOS1 (2021–2024)`: `13.54%` CAGR (`14.23%` strict) | `-9.74%` DD | Sharpe `1.49`
  - `Forward (2025–2026)`: **`22.39%`** CAGR (`23.03%` strict) | **`-5.43%`** DD | Sharpe **`2.49`**

---

## 4. Overfitting & Psychological Reality Check (Why Automation Matters)

- **Losing Streaks & Underwater Pain:** `NQ 60/180` (`36` consecutive losses), `DAX 15m` (`31`), `Gold 1H` (`27`), `Gold Manip` (`10`), `SPX 4h` (`9`); longest combined `1.0×` underwater stretch = **`511` calendar days** (`2016-08-17 → 2018-01-11`).
- **Home-Run Outlier Removal (`1.0×` Personal):**
  - Deleting Top `10` wins: **`$448,955`** (`13.50%` CAGR, `DD -13.74%`, `Sharpe 1.56`)
  - Deleting Top `20` wins: **`$386,882`** (`12.08%` CAGR, `DD -13.74%`, `Sharpe 1.43`)
  - Deleting Top `40` wins: **`$287,324`** (`9.30%` CAGR, `Sharpe 1.16`)
- **Zero-Tuning Generic Textbook EMAs (`NQ 50/150 @ 8R`, `Gold 1H 10/30 @ 4R`, `DAX 20/50 @ 8R`, `SPX 20/50 @ 5R`):**
  - Yields **`$451,885` (`13.52%` CAGR, `-6.94%` Max DD, `1.56` Sharpe)** Personal and **`$178,330` (`$534,989` @ `$300k`, `75` checks, `0` Funded / `0` Eval blowns)** on `2.25×/2.0× → 1.50×` Prop (`3,541` trades, `19.9%` WR). Roughly `~90%` of `Config E`'s return comes from un-tuned trend-following structure and `~1.5%/yr` CAGR (`~10%`) from parameter sharpness.

---

## 5. Darwinex Zero & `ThalesResearch (THA)` Comparison (`1.0×` & `1.5×`)

| Darwinex Metric | `ThalesResearch` (`THA`, Live `2015–Jan 2025`) | **Ours `1.0× Base`** | **Ours `1.5× Mildly Risky`** |
| :--- | :---: | :---: | :---: |
| **Total Return / Max DD** | `+821.48%` / `-15.11%` | **`+425.07%`** (`15.00%` CAGR) / **`-12.42%`** | **`+1,069.34%`** (`23.03%` CAGR) / **`-18.12%`** |
| **Empirical `95%` Monthly VaR (`Curr` / `1y Range`)** | `3.38%` (`0.71%–21.29%`) | **`2.56%`** (`2.29%` / `0.34%–3.63%`) | **`3.83%`** (`3.43%` / `0.53%–5.41%`) |
| **Darwinex `6.5%` VaR Scale Multiplier** | `~1.9×` | **`~2.53×`** | **`~1.70×`** |
| **Avg Daily / Weekly / Monthly (Active)** | `±0.64%` / `±1.77%` / `±4.93%` | **`±0.47%`** / `±0.93%` / `±2.21%` | **`±0.70%`** / `±1.39%` / `±3.32%` |
| **Worst Day / Week / Month** | `-10.05%` / `-13.27%` / `-8.80%` | **`-1.12%`** / **`-2.92%`** / **`-4.07%`** | **`-1.68%`** / **`-4.36%`** / **`-6.05%`** |

- **Key Darwinex Zero Rule:** Targets & `15%` performance fees apply to the **VaR-normalized DARWIN quote (`3.25%–6.5%` monthly VaR)**, not raw MT5 leverage. Trading `4.0×` simply gets scaled *down* (`~0.63×`) by Darwinex's Risk Engine while hurting Risk Stability (`Rs`). Use **`1.0× Base`** (`34:1` Return/DD, easily clearing DarwinIA Gold's `> 2.5:1` ratio) for free Silver/Gold allocations rather than buying high-upfront permanent allocations (`€500`–`€995`) for low `15%` cashflow compared to FundedNext (`80%` split).

![Darwinex Comparison Tearsheet](../artifacts/darwinex_comparison_tearsheet.png)
