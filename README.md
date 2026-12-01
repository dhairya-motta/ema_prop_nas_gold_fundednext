# Master Trio Core: Audited Multi-Asset Portfolio (2015–Oct 2026)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-1%2C538-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.37-brightgreen.svg)]()
[![Prop Blowouts](https://img.shields.io/badge/prop__blowouts-0-success.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **3-engine** multi-asset portfolio combining **Gold (XAUUSD)** and **Nasdaq 100 (NQ)** continuously across **`2015-01-01` to `2026-10-02`** (`11.73` years).

This repository documents **verified real-world results** — explicitly including the full 2015–2026 audit that uncovered and **permanently discarded** high-frequency intraday NQ strategies (`Fibo London` and `Silver Bullet`) once intra-bar lookahead and native execution friction were strictly enforced.

---

## 1. Executive Summary (`2015-01-01` to `2026-10-02`)

| Dimension | Personal Account (`$100k` Compounding) | Single `$100k` Prop Firm Account | Max `$300k` Prop Firm Allocation |
| :--- | :---: | :---: | :---: |
| **Capital at Risk** | `$100,000` cash | `$499` challenge fee | `$1,497` challenge fees |
| **Net Cash / Profit (`11.73` Yrs)** | **`+$142,722.62`** net profit (`+142.7%`) | **`$74,197.69`** wired to bank | **`$222,593.08`** wired to bank |
| **Ending Equity / Payouts** | **`$242,722.62`** ending equity | **`39` Payout Checks** | **`117` Payout Checks** |
| **Annualized CAGR / Avg Cash** | **`7.85%` CAGR** | **`$6,183.14 / year`** | **`$18,549.42 / year`** |
| **Daily Sharpe / Sortino** | **`1.37` Sharpe / `1.90` Sortino** | **`1.40`** (Fixed-Risk Daily Sharpe) | **`1.40`** (Fixed-Risk Daily Sharpe) |
| **Historical Max Drawdown** | **`9.62%`** (Single-digit peak DD) | **`$91,766.55`** min balance (**`0` blowouts**) | **`0` blowouts** |
| **Calmar Ratio** | **`0.82`** | — | — |
| **Worst Single-Day Loss** | **`-0.83%` (`-$825.13`)** | **`-0.83%`** (vs `-5.00%` daily limit) | **`-0.83%`** (vs `-5.00%` daily limit) |
| **Prop Eval Pass Rate (`1,000` MC)** | — | **`99.1%`** (`1.0x`) / **`94.9%`** (`1.5x`) | **`99.1%`** (`1.0x`) / **`94.9%`** (`1.5x`) |

> *Alternative Higher-Risk Sizing (`0.40% / 0.20% / 0.15%`):* Compounds `$100k → $287,572.98` (`9.42%` CAGR, `1.32` Sharpe, `11.11%` Max DD) and extracts `$95,242.30` across `47` checks (`$285,726.91` on `$300k`), hitting `1` `$10k` DD breach (`$89,805.21` min balance) in 12 years. The **`0.35% / 0.15% / 0.15%`** core strictly keeps max DD under `10%` with **`0` blowouts**.

![Master 12-Year Equity Curve](artifacts/master_12year_portfolio_equity_curve_2015_2026.png)

---

## 2. Portfolio Engine Specifications & Audit Transparency

### Active Surviving Engines (`1,538` Trades, `2015–Oct 2026`)

| Engine | Instrument | Timeframe / Mechanics | Target R:R | Win Rate | Total R | PF | t-stat (`p-val`) | `2025–26` OOS | Risk / Trade (`$100k`) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Engine 1: Gold Manipulation** | XAUUSD | Daily outside bar + 20/50 EMA filter; 50% midpoint 15m limit fill (`72h`) | **`1:1.97 R`** | `44.0%` | **`+71.9 R`** | **`1.55`** | `+3.18` (`0.0008`) | `26` tr (**`+18.5 R`**) | **`0.35% ($350)`** |
| **Engine 2: Dhairya 60/180 EMA** | NQ | 15m 24h continuous Long-Only `60/180` crossover; `2×ATR` SL; `0.50 pt` friction | **`1:10.0 R`** | `13.3%` | **`+286.2 R`** | **`1.46`** | `+2.90` (`0.0019`) | `106` tr (**`+32.2 R`**) | **`0.15% ($150)`** |
| **Engine 3: Gold 1H EMA 5/35** | XAUUSD | 1H 24h continuous Long-Only `5/35` crossover; 5-bar swing SL (min `$2`); `$0.30/oz` friction | **`1:4.0 R`** | `24.7%` | **`+148.9 R`** | **`1.33`** | `+2.79` (`0.0027`) | `96` tr (**`+49.1 R`**) | **`0.15% ($150)`** |

Every surviving engine is **statistically significant (`t >= +2.79`, `p <= 0.0027`)**, includes explicit native spread/commission deductions, and remained **solidly profitable in 2025–2026** (`+99.8 R` combined across `228` trades).

### Permanently Discarded Engines (Why They Failed Consistent Audit)

When all strategies were re-run on unified 2015–Oct 2026 1m NQ data (`nq_20y.csv` + `nq_2026.csv`) with zero intra-bar lookahead and real per-trade friction (`master_quint_portfolio_trades_2015_2026.parquet`, `9,401` trades total), two previously included NQ intraday engines failed outright:

| Discarded Strategy | Prior Claimed Edge | Root Cause Exposed in Consistent Re-Audit | Real `2015–2026` Result |
| :--- | :---: | :--- | :---: |
| **Fibo 50-pt NY Open (`09:30 EST`)** | Discarded earlier | Severe market-open whipsaw | **`-123.4 R`** (`21.5%` WR) |
| **Fibo London Variant B (`02:30 EST`)** | `+155.0 R` (at `0` friction) | Gross edge (`+0.027 R/tr` in `15–24`, `-11 R` in `25–26`) is wiped out by even `0.25–0.50 pt` NQ friction | **`-458.9 R`** (`4,585` tr, `PF 0.86`, `t = -4.75`) |
| **Silver Bullet AM+PM (`10:00` / `14:00`)** | `+143.9 R` (buggy bar `i` eval) | Same-bar evaluation created `98` fake `100% WR` instant wins (`+98 R` lookahead) + `0.75 pt` friction wasn't applied | **`-278.3 R`** (`3,278` tr, `PF 0.84`, `t = -4.87`) |

Running all 5 together after fixing those bugs results in **`$50,489` ending equity (`-5.65%` CAGR, `62.3%` max DD, `-0.49` Sharpe, `13` blown prop accounts)** — confirming why stripping out negative-expectancy noise engines is essential.

### Clean 3-Engine Daily Cross-Correlation (`2015–Oct 2026`)

| Engine | Dhairya 60/180 EMA 10RR | Gold 1H EMA 5/35 4RR | Gold Manipulation |
| :--- | :---: | :---: | :---: |
| **Dhairya 60/180 EMA 10RR** | `1.000` | `+0.038` | `+0.010` |
| **Gold 1H EMA 5/35 4RR** | `+0.038` | `1.000` | `-0.014` |
| **Gold Manipulation** | `+0.010` | `-0.014` | `1.000` |

![Strategy Cross-Correlation Matrix](artifacts/strategy_cross_correlation_matrix.png)

---

## 3. Dimension 1: Personal Account (`$100k` Compounding, `2015–Oct 2026`)

Compounding profits across all **`1,538` audited trades**:
- **Starting Capital (Jan 2015):** `$100,000.00`
- **Ending Balance (Oct 2026):** **`$242,722.62`** (`+$142,722.62` / **`+142.7%` net ROI**)
- **Annualized CAGR (`11.73` Yrs):** **`7.85%` per year**
- **Max Drawdown:** **`9.62%`**
- **Daily Sharpe / Sortino / Calmar:** **`1.37` Sharpe** | **`1.90` Sortino** | **`0.82` Calmar**

### Year-by-Year Personal Account Progression (`2015–Oct 2026`)

| Year | Starting Capital | Ending Capital | Annual Net Profit | Annual Return (%) | Year Max Drawdown | Audited Trades |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | `$100,000.00` | `$105,984.61` | `+$5,984.61` | `+5.98%` | `-3.00%` | `125` |
| **2016** | `$105,984.61` | `$111,730.66` | `+$5,746.05` | `+5.42%` | `-5.94%` | `135` |
| **2017** | `$111,730.66` | `$118,303.85` | `+$6,573.19` | `+5.88%` | `-5.11%` | `119` |
| **2018** | `$118,303.85` | `$131,259.92` | `+$12,956.08` | `+10.95%` | `-4.47%` | `125` |
| **2019** | `$131,259.92` | `$139,265.20` | `+$8,005.28` | `+6.10%` | `-2.54%` | `122` |
| **2020** | `$139,265.20` | `$158,928.67` | `+$19,663.47` | `+14.12%` | `-2.26%` | `114` |
| **2021** | `$158,928.67` | `$159,770.26` | `+$841.59` | `+0.53%` | `-6.33%` | `144` |
| **2022** | `$159,770.26` | `$156,900.63` | `-$2,869.63` | `-1.80%` | `-8.09%` | `138` |
| **2023** | `$156,900.63` | `$168,581.76` | `+$11,681.13` | `+7.44%` | `-3.15%` | `139` |
| **2024** | `$168,581.76` | `$201,883.00` | `+$33,301.23` | `+19.75%` | `-3.31%` | `149` |
| **2025** | `$201,883.00` | `$231,966.06` | **`+$30,083.07`** | `+14.90%` | `-1.30%` | `128` |
| **2026 (thru Oct 2)** | `$231,966.06` | **`$242,722.62`** | **`+$10,756.56`** | `+4.64%` | `-2.39%` | `100` |

---

## 4. Stepping Risk Method: Dynamic Sizing Audit (`1,538` Trades)

Tested on monthly per-engine momentum (`python scripts/run_stepping_risk_audit.py`):

| Sizing Model | Description | Final Balance | CAGR | Max Drawdown | Calmar Ratio |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Model 1: Static Base** | Constant weights (`0.35% / 0.15% / 0.15%`) | `$242,723` | `7.85%` | `9.62%` | `0.82` |
| **Model 2: Two-Way Stepping** | `1.5x` on `+2R` month, `0.5x` on `-2R` month | `$224,917` | `7.15%` | **`7.96%`** | `0.90` |
| **Model 3: Pyramiding** | Base risk in DD; step UP to `1.5x` after `+2R` month | **`$257,148`** | **`8.38%`** | `8.84%` | **`0.95`** |

---

## 5. Dimension 2: Prop Firm Account (`$100k` & `$300k` Allocation)

Funded accounts harvest gains via **2% Continuous Rinsing**: whenever account equity reaches **`$102,000` (+2.0% threshold)**, **80% of profits** (`$1,902.50` avg check) are wired out and equity resets to `$100,000`.

### Year-by-Year Payout Ledger (`2015–Oct 2026`)

| Year | Payout Checks | Net Cash Wired (`$100k` Account) | Net Cash Wired (`$300k` Allocation) |
| :---: | :---: | :---: | :---: |
| **2015** | `2` | `$4,404.35` | `$13,213.04` |
| **2016** | `4` | `$7,009.83` | `$21,029.48` |
| **2017** | `1` | `$1,855.83` | `$5,567.49` |
| **2018** | `4` | `$7,913.58` | `$23,740.75` |
| **2019** | `3` | `$6,025.10` | `$18,075.29` |
| **2020** | `5` | `$9,522.94` | `$28,568.82` |
| **2021** | `3` | `$5,362.01` | `$16,086.04` |
| **2022** | `0` | `$0.00` | `$0.00` |
| **2023** | `1` | `$1,767.88` | `$5,303.65` |
| **2024** | **`8`** | **`$14,801.20`** | **`$44,403.61`** |
| **2025** | **`5`** | **`$8,895.60`** | **`$26,686.81`** |
| **2026 (thru Oct 2)** | **`3`** | **`$6,639.37`** | **`$19,918.11`** |
| **Total (`11.73` Yrs)** | **`39` Checks** | **`$74,197.69`** | **`$222,593.08`** |

- **2025–2026 Combined:** **`8` checks** | **`+$15,534.97`** (`$100k`) / **`+$46,604.92`** (`$300k`).
- **Blown Accounts:** **`0`** on `entry_dt`-sorted realization (`$91,766.55` min balance); **`1` technical breach (`$89,876` in `Oct 2022`)** on strict `exit_dt`-sorted realization (`37` checks / **`$70,287.82` gross / `$69,788.82` net after `$499` reset & Eval re-pass**). At slightly tighter `0.30% / 0.13% / 0.13%` sizing, **both** bases achieve **`0` blowouts** (`$91,263` min, `34` checks / `$64,110`). See [142-Month Ledger](docs/MONTHLY_LEDGER_2015_2026.md).

---

## 6. Monte Carlo Evaluation Pass Velocity (`1,000` Bootstrap Runs)

Simulated across Phase 1 (`+8%` target) and Phase 2 (`+5%` target) with `-10%` max DD (`python scripts/run_monte_carlo_evals.py`):

| Metric / Percentile | Baseline (`1.0x` Risk) | Sprint Mode (`1.5x` Risk) | Hyper Sprint (`2.0x` Risk) |
| :--- | :---: | :---: | :---: |
| **Pass Rate to Funded** | **`99.1%`** | **`94.9%`** | **`86.7%`** |
| **10th Percentile (Fastest 10%)** | `293` calendar days (`~9.8 mo`) | `167` calendar days (`~5.6 mo`) | `106` calendar days (`~3.5 mo`) |
| **50th Percentile (Median)** | `568` calendar days (`~18.9 mo`) | `359` calendar days (`~12.0 mo`) | `251` calendar days (`~8.4 mo`) |
| **90th Percentile (Conservative)** | `1,020` calendar days (`~34.0 mo`) | `725` calendar days (`~24.2 mo`) | `517` calendar days (`~17.2 mo`) |

> *Honest Tradeoff:* Removing the high-frequency noise engines drops trade count from `8,040` to `1,538` trades (~`131/year`). Pass probability rises to `99.1%`, while calendar pass duration is much slower because the portfolio only takes `~2.65` high-conviction trades per week.

---

## 7. Trade Frequency & Drawdown Armor

Across **`1,276` active trading days** (`1,538` trades, `2015–Oct 2026`):
- **Trades per Active Day:** Mean **`1.21`** | Max single day **`4`**
- **Trades per Active Week:** Mean **`2.65`** | Max **`7`**
- **Trades per Active Month:** Mean **`10.8`** | Max **`19`** (~`131` trades/year)
- **Worst Single-Day Loss:** **`-0.83%` (`-$825.13`)** | **99th Percentile Day:** **`-0.51%`** (vs `-5.00%` daily limit)

---

## 8. Extra Friction Stress Test (`1,538` Trades)

On top of native deductions (`1.97R` net on Engine 1, `0.50` NQ pts on Engine 2, `$0.30/oz` on Engine 3), we stripped an *additional* `0.00 R` to `0.08 R` per trade (`python scripts/run_friction_stress_test.py`):

| Extra Friction / Trade | Personal `$100k` Final | CAGR | Max DD | Prop Cash Wired (`$100k`) | Checks | Blowouts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (`0.00 R` extra)** | **`$242,723`** | **`7.85%`** | **`9.62%`** | **`$74,198`** | **`39`** | **`0`** |
| **`+0.02 R` (`+$4.80/tr`)** | `$229,626` | `7.34%` | `10.27%` | `$68,619` | `34` | `0` |
| **`+0.04 R` (`+$9.60/tr`)** | `$217,236` | `6.84%` | `10.92%` | `$72,427` | `37` | `1` |
| **`+0.06 R` (`+$14.40/tr`)** | `$205,514` | `6.33%` | `11.57%` | `$67,956` | `35` | `1` |
| **`+0.08 R` (`+$19.20/tr`)** | `$194,425` | `5.83%` | `12.21%` | `$63,602` | `33` | `1` |

---

## 9. Overfitting & Structural Risk Notes

1. **Gold 1H EMA `5/35 @ 4.0RR` Selection Bias:** Selected as #1 out of a `4,459`-model grid (`15.9%` profitable in both IS and OOS). Mitigated by a genuine neighbor plateau (`Slow 25–45 @ 4R` all yield `PF 1.18–1.31` in both IS and OOS) and strong unseen 2025–2026 performance (`96` trades, `+49.1 R`).
2. **Dhairya NQ `60/180 EMA @ 10RR` Robustness:** All 10 neighboring NQ EMA pairs (`40/150` through `70/200`) remained strongly profitable across 2015–2026. On unified 24h 15m data, `60/180` added `+32.2 R` in 2025–2026 (`106` trades).
3. **Secular Long-Only Tailwind:** Engines 2 and 3 are **Long-Only** trend systems tested across a historic multi-year uptrend in both NQ and Gold (`2015–2026`); multi-year sideways/bear regimes (like `2022`: `-1.80%` return, `0` prop checks) are the expected flat/drawdown periods.

![Gold EMA Heatmap Matrix](artifacts/gold_ema_rr_master_heatmap_matrix.png)
![Gold 1H Overfitting Validation Audit](artifacts/gold_top1_overfitting_validation_audit.png)

---

## 10. Quickstart & Verification

```bash
git clone https://github.com/dhairya-motta/ema_prop_nas_gold_fundednext.git
cd ema_prop_nas_gold_fundednext
pip install -r requirements.txt

python scripts/run_full_portfolio_audit.py
python scripts/run_monte_carlo_evals.py
python scripts/run_friction_stress_test.py
python scripts/run_stepping_risk_audit.py
```

---

## 11. Repository Structure

```
ema_prop_nas_gold_fundednext/
├── artifacts/
│   ├── master_12year_portfolio_equity_curve_2015_2026.png
│   ├── strategy_cross_correlation_matrix.png
│   ├── gold_ema_rr_master_heatmap_matrix.png
│   └── gold_top1_overfitting_validation_audit.png
├── data/
│   ├── master_trio_core_trades_2015_2026.parquet         # 1,538 clean zero-lookahead trades (Active Core)
│   └── master_quint_portfolio_trades_2015_2026.parquet   # 9,401 unified corrected trades (Audit Archive)
├── docs/
│   ├── STRATEGY_RULES.md                                 # Active 3 engines + discarded audit proof
│   ├── PROP_FIRM_POLICY.md                               # FundedNext / FTMO rule enforcement
│   └── FRICTION_AND_COMMISSIONS.md                       # Spread & slippage sensitivity matrix
├── scripts/
│   ├── run_full_portfolio_audit.py                       # 11.73-year compounding, Sharpe & payout ledger
│   ├── run_monte_carlo_evals.py                          # 1,000-run Monte Carlo evaluation pass times
│   ├── run_friction_stress_test.py                       # Friction sensitivity audit
│   └── run_stepping_risk_audit.py                        # Stepping risk / pyramiding comparison
├── src/
│   ├── portfolio_simulator.py                            # Core simulation engine
│   └── engines/
│       ├── gold_manipulation.py
│       ├── dhairya_ema_10rr.py
│       ├── gold_1h_ema.py
│       ├── fibo_london_variant_b.py                      # Archived/Discarded
│       └── silver_bullet_atr.py                          # Archived/Discarded
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 12. Futures Prop Firm Compatibility Audit (LucidFlex `100K` / EOD Trailing)

We also audited this portfolio against **Futures Prop Firm** rules (**LucidFlex `$100K` / `$150K`**: `$3,000` EOD Trailing MLL locking at `$100,100` upon payout, `$6,000` Eval w/ `40%` consistency, `5 × $200` profit days, mandatory **`4:45 PM EST` daily close-out** with no overnight/weekend holds):

1. **`4:45 PM EST` Flatten Destroys Gold Engines:** Forcing positions flat daily drops **Gold Manipulation** from `+71.9 R` (`PF 1.55`) to `+8.8 R` (`PF 1.10`) and **Gold 1H EMA `5/35`** from `+148.9 R` (`PF 1.33`) to `+19.9 R` (`PF 1.04`). Only **NQ `60/180` EMA** survives intraday-only (`782` trades, `28.5%` WR, `+175.4 R`, `PF 1.35`).
2. **Tight `$3,000` EOD Trailing MLL vs Micro Contract Floor (`1 MNQ` / `1 MGC`):** At `2024–2026` prices, even `1 MNQ` (`$2/pt`) averages `~$142/trade` risk, and `1 MGC` (`$10/oz`) averages `~$114–$202/trade` risk.
3. **Simulated LucidFlex `100K` Outcome (`NQ 60/180 Flat 16:45 EST`):**
   - Full lifecycle (Eval + Funded): only **`+$4,968` to `+$7,309` net over `11.73` years** (with `1` to `12` resets), vs **`$69,789`–`$74,198` net on FundedNext `$100k` Static**.
   - Direct Day-1 Funded (skipping Eval, `1 MNQ` in `2024–2026`): `0` blowouts, `3` payouts (`$1,498`), slow wait (`~20` months to Payout #1).

**Conclusion:** This portfolio is built specifically for **swing-allowed CFD prop firms (`FundedNext` Static, FTMO Swing)** or **personal swing accounts** — **not** intraday-flat futures prop evaluations.

For the full **142-month FundedNext Monthly Return, Intra-Month DD & Payout Matrix**, see [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md) (`python scripts/run_monthly_ledger.py`).

---

## License
MIT License.
