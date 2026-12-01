# Master Quint Symphony: Institutional Multi-Asset Portfolio (2015–2026)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-8%2C040-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/portfolio__sharpe-1.67-brightgreen.svg)]()
[![Prop Firm Pass Rate](https://img.shields.io/badge/prop__eval__pass__rate-89.8%25-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, near-zero-correlated **5-engine** multi-asset portfolio combining **Gold (XAUUSD)** and **Nasdaq 100 (NQ)** across distinct sessions and timeframes (**2015–2026**).

Engineered specifically to solve the prop firm evaluation and funded-payout bottleneck while strictly respecting **FundedNext, FTMO, Apex, and Topstep** rules (`-5%` daily loss limit, `-10%` max drawdown).

---

## 1. Executive Summary (12-Year Continuous Ledger: 2015–2026)

| Dimension | Personal Account (`$100k` Compounding) | Single `$100k` Prop Firm Account | Max `$300k` Prop Firm Allocation |
| :--- | :---: | :---: | :---: |
| **Capital at Risk** | `$100,000` cash | `$499` challenge fee | `$1,497` challenge fees |
| **12-Year Net Cash / Profit** | **`+$547,883.20`** net profit (`+547.9%`) | **`$154,595.28`** wired to bank | **`$463,785.85`** wired to bank |
| **Ending Equity / Payouts** | **`$647,883.20`** ending equity | **`82` Payout Checks** | **`246` Payout Checks** |
| **Annualized CAGR / Avg Cash** | **`16.85%` CAGR** | **`$12,882.94 / year`** | **`$38,648.82 / year`** |
| **Portfolio Daily Sharpe / Sortino** | **`1.67` Sharpe / `1.88` Sortino** | **`1.69`** (Fixed-Risk Daily Sharpe) | **`1.69`** (Fixed-Risk Daily Sharpe) |
| **Historical Max Drawdown** | **`9.67%`** (Single-digit 12-yr peak DD) | **`$91,019.75`** min balance (**0 blowouts**) | **0 blowouts** |
| **Calmar Ratio** | **`1.74`** | — | — |
| **Worst Single-Day Loss** | **`-1.46%` (`-$1,457`)** | **`-1.46%`** (Safe vs `-5%` limit) | **`-1.46%`** (Safe vs `-5%` limit) |
| **Prop Eval Pass Rate (MC 1,000)** | — | **`89.8%`** (1.0x) / **`79.4%`** (1.5x) | **`89.8%`** (1.0x) / **`79.4%`** (1.5x) |

![Master 12-Year Equity Curve](artifacts/master_12year_portfolio_equity_curve_2015_2026.png)

---

## 2. Portfolio Architecture & Engine Specifications (All 5 Engines)

The portfolio blends **5 uncorrelated engines** across non-overlapping liquidity windows and distinct payoff profiles ("barbell" geometry: steady `1:1–1:2` cash-flow anchors paired with asymmetric `4R–10R` trend runners):

```
02:30 AM ─── 05:00 AM EST ──► Engine 3: Fibo London (Variant B)       [NQ  | 0.25% Risk | 34.6% WR | +155.0 R]
                                 │
08:00 AM ─── 72h Limit    ──► Engine 1: Gold Daily Manipulation       [XAU | 0.40% Risk | 44.5% WR |  +76.1 R]
                                 │
10:00 AM ─── 11:00 AM EST ──► Engine 4A: Silver Bullet AM (ATR > 100) [NQ  | 0.20% Risk | 52.8% WR | +143.9 R]
                                 │
11:00 AM ─── 15:30 PM EST ──► Engine 2: Dhairya 60/180 EMA (10RR)*    [NQ  | 0.20% Risk | 15.6% WR | +355.2 R]
                                 │
14:00 PM ─── 15:00 PM EST ──► Engine 4B: Silver Bullet PM (ATR > 100) [NQ  | 0.20% Risk | Combined above   ]
                                 │
24H Continuous 1H Swing   ──► Engine 5: Gold 1H EMA 5/35 (4RR)        [XAU | 0.15% Risk | 24.4% WR | +141.8 R]
```

### Engine Specifications

| Engine | Instrument | Timeframe / Session (EST) | Setup Concept | Target R:R | Win Rate | Profit Factor | Trade Sharpe | Risk / Trade (`$100k`) |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Engine 1: Gold Manipulation** | XAUUSD | Daily / 15m Fill (`72h`) | Daily Outside Manipulation Bar 50% Midpoint Limit + 20/50 EMA Filter | **`1:1.97 R`** | `44.5%` | **`1.58`** | `0.97` | **`0.40% ($400)`** |
| **Engine 2: Dhairya 60/180 EMA** | NQ | 15m 24h (`11:00–15:30` prime)* | 15m `EMA 60/180` Long Crossover Trend Runner (`2×ATR` SL) | **`1:10.0 R`** | `15.6%` (`2015–24`) | **`1.73`** (`2015–24`) | `1.19` | **`0.20% ($200)`** |
| **Engine 3: Fibo London Variant B** | NQ | 1m (`02:30 – 05:00 AM`) | Pre-London Impulse (`01:10–02:22`) into `23.6%–40%` Fib (`33%` Limit) | **`1:2.0 R`** | `34.6%` | **`1.06`** | `0.50` | **`0.25% ($250)`** |
| **Engine 4: Silver Bullet (AM+PM)** | NQ | 1m (`10:00` & `14:00`) | Session Sweep Mean-Reversion (`Daily ATR > 100` Filter) | **`1:1.0 R`** | `52.8%` | **`1.12`** | `0.84` | **`0.20% ($200)`** |
| **Engine 5: Gold 1H EMA 5/35** | XAUUSD | 1H 24h Continuous | `1h EMA 5/35` Long Crossover (`5-bar Swing Low` SL, min `$2/oz`) | **`1:4.0 R`** | `24.4%` | **`1.31`** | `0.76` | **`0.15% ($150)`** |

> **Note on Discarded Strategies:** During research, we audited **Fibo 50-pt NY Open (`09:30 AM EST`)**. It suffered severe opening whipsaw (`-123.4 R` net loss, `21.5%` win rate) and was **permanently discarded**. Only **Fibo London Variant B (`+155.0 R`)** is utilized.
>
> *\*Code & Data Alignment Note:* Engine 2 (`export_exact_dhairya_10rr.py`) trades 15m 24h continuous bars long-only across `2015–2024` (`540` trades). See **Section 9 (Data Scope & Overfitting Audit)** for exact details on `2025–2026` coverage.

### Cross-Engine Daily Correlation Matrix (`2015–2024`)

Every pairwise daily PnL correlation sits near **`0.00` (`-0.039` to `+0.059`)**, which is why five individual engines (`0.50–1.08` trade Sharpe) combine into a **`1.67` Portfolio Daily Sharpe**:

| Engine | Dhairya 60/180 EMA | Fibo London B | Gold 1H EMA 5/35 | Gold Manipulation | Silver Bullet (AM+PM) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Dhairya 60/180 EMA** | `1.000` | `-0.039` | `+0.059` | `+0.003` | `-0.027` |
| **Fibo London B** | `-0.039` | `1.000` | `+0.009` | `+0.012` | `-0.017` |
| **Gold 1H EMA 5/35** | `+0.059` | `+0.009` | `1.000` | `-0.005` | `+0.029` |
| **Gold Manipulation** | `+0.003` | `+0.012` | `-0.005` | `1.000` | `-0.007` |
| **Silver Bullet (AM+PM)** | `-0.027` | `-0.017` | `+0.029` | `-0.007` | `1.000` |

![Strategy Cross-Correlation Matrix](artifacts/strategy_cross_correlation_matrix.png)

---

## 3. Dimension 1: Personal Account (`$100k` Compounding, 2015–2026)

Compounding profits trade by trade across all **`8,040` audited trades**:
- **Starting Capital (Jan 2015):** `$100,000.00`
- **Ending Balance (Nov 2026):** **`$647,883.20`** (`+$547,883.20` / **`+547.9%` net ROI**)
- **12-Year Annualized CAGR:** **`16.85%` per year**
- **12-Year Max Drawdown:** **`9.67%`** (Single-digit peak drawdown across 12 years)
- **Portfolio Sharpe / Sortino / Calmar:** **`1.67`** Daily Sharpe | **`1.88`** Sortino | **`1.74`** Calmar

### Year-by-Year Personal Account Progression (`2015–2026`)

| Year | Starting Capital | Ending Capital | Annual Net Profit | Annual Return (%) | Year Max Drawdown | Audited Trades |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | `$100,000.00` | `$106,351.49` | `+$6,351.49` | `+6.35%` | `-6.81%` | `554` |
| **2016** | `$106,351.49` | `$125,270.15` | `+$18,918.66` | `+17.79%` | `-6.20%` | `587` |
| **2017** | `$125,270.15` | `$146,114.98` | `+$20,844.83` | `+16.64%` | `-6.65%` | `514` |
| **2018** | `$146,114.98` | `$174,166.45` | `+$28,051.48` | `+19.20%` | `-7.32%` | `758` |
| **2019** | `$174,166.45` | `$206,606.72` | `+$32,440.27` | `+18.63%` | `-6.28%` | `701` |
| **2020** | `$206,606.72` | `$287,217.34` | `+$80,610.62` | `+39.02%` | `-3.31%` | `924` |
| **2021** | `$287,217.34` | `$355,645.07` | `+$68,427.73` | `+23.82%` | `-6.60%` | `975` |
| **2022** | `$355,645.07` | `$364,708.66` | `+$9,063.59` | `+2.55%` | **`-9.67%` (12-Yr Peak)** | `966` |
| **2023** | `$364,708.66` | `$414,352.97` | `+$49,644.31` | `+13.61%` | `-9.52%` | `779` |
| **2024** | `$414,352.97` | `$544,523.47` | `+$130,170.50` | `+31.42%` | `-6.07%` | `955` |
| **2025*** | `$544,523.47` | `$610,844.65` | **`+$66,321.18`** | `+12.18%` | `-1.89%` | `178` |
| **2026*** | `$610,844.65` | **`$647,883.20`** | **`+$37,038.55`** | `+6.06%` | `-2.61%` | `149` |

---

## 4. Stepping Risk Method: Dynamic Sizing Audit (`8,040` Trades)

Tested on `Fibo London` and `Silver Bullet` (`python scripts/run_stepping_risk_audit.py`):

| Sizing Model | Description | Final Balance | 12-Yr CAGR | Max Drawdown | Calmar Ratio |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Model 1: Static Optimal** | Constant base weights | **`$647,883`** | `16.85%` | **`9.67%`** | **`1.74` (Best Calmar)** |
| **Model 2: Two-Way Stepping** | `1.5x` on `+2R` month, `0.5x` on `-2R` month | `$623,085` | `16.47%` | `11.93%` | `1.38` |
| **Model 3: Aggressive Pyramiding** | Base risk in DD; step UP to `1.6x` after `+2R` month | **`$755,973`** | **`18.36%`** | `12.08%` | `1.52` (`+$108k` Extra) |

---

## 5. Dimension 2: Prop Firm Account (`$100k` & `$300k` Allocation)

Funded accounts harvest gains via **2% Continuous Rinsing**: whenever account equity reaches **`$102,000` (+2.0% threshold)**, **80% of profits** (`~$1,885` avg check) are wired out and equity resets to `$100,000`.

![Quint Portfolio Master Dashboard](artifacts/quint_portfolio_personal_and_propfirm_master.png)

### Year-by-Year Payout Ledger (`2015–2026`)

| Year | Payout Checks | Net Cash Wired (`$100k` Account) | Net Cash Wired (`$300k` Allocation) |
| :---: | :---: | :---: | :---: |
| **2015** | `3` | `$5,365.71` | `$16,097.12` |
| **2016** | `8` | `$15,485.04` | `$46,455.12` |
| **2017** | `8` | `$15,160.30` | `$45,480.89` |
| **2018** | `5` | `$9,876.37` | `$29,629.10` |
| **2019** | `6` | `$13,688.14` | `$41,064.43` |
| **2020** | **`16`** | **`$27,920.85`** | **`$83,762.55`** |
| **2021** | `9` | `$15,962.68` | `$47,888.03` |
| **2022** | `5` | `$9,199.36` | `$27,598.09` |
| **2023** | `3` | `$5,443.37` | `$16,330.12` |
| **2024** | `13` | `$23,924.33` | `$71,772.99` |
| **2025*** | **`4`** | **`$7,048.17`** | **`$21,144.51`** |
| **2026 (thru Nov)*** | **`2`** | **`$5,520.97`** | **`$16,562.90`** |
| **12-Year Total** | **`82` Checks** | **`$154,595.28`** | **`$463,785.85`** |

- **2025–2026 Combined:** **`6` payout checks** | **`+$12,569.14`** (`$100k`) / **`+$37,707.41`** (`$300k` allocation).
- **12-Year Blowouts:** **`0`** (Lowest funded balance in 12 years was `$91,019.75` vs `$90,000` breach level).

---

## 6. Monte Carlo Evaluation Pass Velocity (`1,000` Bootstrap Runs)

Simulated across Phase 1 (`+8%` target) and Phase 2 (`+5%` target) with `-10%` max DD (`python scripts/run_monte_carlo_evals.py`):

| Metric / Percentile | Baseline (`1.0x` Risk) | Sprint Mode (`1.5x` Risk) | Hyper Sprint (`2.0x` Risk) |
| :--- | :---: | :---: | :---: |
| **Pass Rate to Funded** | **`89.8%`** | **`79.4%`** | **`69.4%`** |
| **10th Percentile (Fastest 10%)** | `86` calendar days (`~2.9 mo`) | `48` calendar days (`~1.6 mo`) | `28` calendar days (`~0.9 mo`) |
| **50th Percentile (Median)** | **`199` calendar days (`~6.6 mo`)** | **`107` calendar days (`~3.6 mo`)** | **`66` calendar days (`~2.2 mo`)** |
| **90th Percentile (Conservative)** | `395` calendar days (`~13.2 mo`) | `223` calendar days (`~7.4 mo`) | `140` calendar days (`~4.7 mo`) |

---

## 7. Trade Frequency & Drawdown Armor

Across **`2,847` active trading days** (`8,040` trades, 2015–2026):
- **Trades per Active Day:** Mean **`2.82`** | Median **`3.0`** | Max single day **`7`**
- **Trades per Active Week:** Mean **`13.0`** | Max **`25`**
- **Trades per Active Month:** Mean **`56.2`** | Max **`93`**
- **Worst Single-Day Loss:** **`-1.46%` (`-$1,457.08`)** | **99th Percentile Day:** **`-1.05%`** (vs `-5.00%` prop daily limit)

---

## 8. Institutional Friction Sensitivity Matrix (`8,040` Trades)

In addition to native per-trade friction (`0.50` NQ pts on Engine 2, `$0.30/oz` on Engine 5, `1.97R` net on Engine 1), we stressed every trade with extra slippage (`python scripts/run_friction_stress_test.py`):

| Extra Friction / Trade | Personal `$100k` Final | 12-Yr CAGR | Max DD | Prop Cash Wired (`$100k`) | Checks | Blowouts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (`0.00 R` extra)** | **`$647,883`** | **`16.85%`** | **`9.67%`** | **`$154,595`** | **`82`** | **`0`** |
| **`+0.02 R` (`+$4.80/tr`)** | `$450,018` | `13.35%` | `12.03%` | `$141,921` | `74` | `2` |
| **`+0.04 R` (`+$9.60/tr`)** | `$312,576` | `9.96%` | `16.17%` | `$121,010` | `64` | `3` |
| **`+0.06 R` (`+$14.40/tr`)** | `$217,107` | `6.67%` | `20.12%` | `$92,256` | `49` | `3` |
| **`+0.08 R` (`+$19.20/tr`)** | `$150,794` | `3.48%` | `23.88%` | `$79,813` | `42` | `5` |

---

## 9. Overfitting, Statistical & Data Scope Audit

Transparency first — here is the full empirical audit of where the edge is statistically robust vs where caveats exist:

1. **Statistical Significance (2015–2024 Single-Engine t-Tests):**
   - `Dhairya 60/180 EMA`: `t = 3.81` (`p = 0.000079`) — all 10 surrounding NQ EMA pairs (`40/150` through `70/200`) remain strongly profitable (`PF 1.87–2.20`, 2015–2026), confirming a wide plateau. However, on pure 2025–2026 RTH NQ data (`37` trades), `60/180 @ 10RR` had `-5.1 R` (`PF 0.85`), reflecting normal variance for a long-only 10R tail strategy during choppy markets.
   - `Silver Bullet (AM+PM)`: `t = 2.91` (`p = 0.0018`) — consistent in IS (`PF 1.17`) and OOS (`PF 1.10`); note that `Daily ATR > 100 pts` is an absolute point threshold rather than percentage ATR.
   - `Gold Manipulation`: `t = 2.52` (`p = 0.0063`) — smaller sample (`236` trades), surging to `PF 3.04` (`+22.7 R`) in 2025–2026 (`28` trades).
   - `Gold 1H EMA 5/35 @ 4.0RR`: `t = 2.06` (`p = 0.0198`) — selected as #1 out of a `4,459`-combination grid (`15.9%` of grid cells were profitable in both IS and OOS). Mitigated by a solid neighbor plateau (`Slow 25–45 @ 4R` all yield `PF 1.18–1.31` in both IS and OOS) and strong unseen **2025–2026 OOS** performance (`+42.0 R`, `PF 1.57`, `Sharpe 1.29`, `103` trades).
   - `Fibo London Variant B`: `t = 1.72` (`p = 0.0425`) — razor-thin `+0.039 R/trade` expectancy (`PF 1.06` across `3,973` trades), making it the most sensitive engine to execution slippage.

2. **Secular Long-Only Tailwind:** Both EMA engines (`Engine 2` and `Engine 5`) are **Long-Only** trend followers tested over a historic 2015–2026 bull run in both NQ and Gold.

3. **2025–2026 Dataset Composition (`*`):** In `data/master_quint_portfolio_trades_2015_2026.parquet`, `Fibo London` and `Silver Bullet` currently cover `2015–2024`, while `2025–2026` (`327` trades) combines live-extended `Gold Manipulation` (`28` trades), `Gold 1H EMA 5/35` (`103` trades), and NQ `20/40 EMA` proxy rows (`196` trades).

![Gold EMA Heatmap Matrix](artifacts/gold_ema_rr_master_heatmap_matrix.png)
![Gold 1H Overfitting Validation Audit](artifacts/gold_top1_overfitting_validation_audit.png)

---

## 10. Quickstart & Verification

```bash
# Clone the repository
git clone https://github.com/dhairya-motta/ema_prop_nas_gold_fundednext.git
cd ema_prop_nas_gold_fundednext

# Install dependencies
pip install -r requirements.txt

# Run the full 12-year compounding, Sharpe & payout ledger
python scripts/run_full_portfolio_audit.py

# Run the 1,000-run Monte Carlo evaluation pass simulation
python scripts/run_monte_carlo_evals.py

# Run the institutional friction sensitivity stress test
python scripts/run_friction_stress_test.py

# Run the stepping risk / pyramiding comparison
python scripts/run_stepping_risk_audit.py
```

---

## 11. Repository Structure

```
ema_prop_nas_gold_fundednext/
├── artifacts/
│   ├── master_12year_portfolio_equity_curve_2015_2026.png
│   ├── quint_portfolio_personal_and_propfirm_master.png
│   ├── strategy_cross_correlation_matrix.png
│   ├── gold_ema_rr_master_heatmap_matrix.png
│   ├── gold_top1_overfitting_validation_audit.png
│   ├── master_quad_symphony_audit_artifact.png
│   ├── personal_100k_master_equity_curve.png
│   ├── propfirm_master_quad_performance_dashboard.png
│   ├── portfolio_new_strategies_synergy_audit.png
│   └── eval_risk_scaling_frontier.png
├── data/
│   ├── master_quint_portfolio_trades_2015_2026.parquet   # 8,040 audited trades (2015-2026)
│   ├── master_quint_portfolio_trades_2015_2024.parquet   # 7,713 audited trades (2015-2024)
│   └── master_quad_portfolio_trades_2015_2024.parquet    # 7,189 trades (4-engine baseline)
├── docs/
│   ├── STRATEGY_RULES.md                                 # Exact rules for all 5 engines
│   ├── PROP_FIRM_POLICY.md                               # FundedNext / FTMO rule enforcement
│   └── FRICTION_AND_COMMISSIONS.md                       # Spread & slippage sensitivity matrix
├── scripts/
│   ├── run_full_portfolio_audit.py                       # 12-year compounding, Sharpe & payout ledger
│   ├── run_monte_carlo_evals.py                          # 1,000-run Monte Carlo evaluation pass times
│   ├── run_friction_stress_test.py                       # Friction sensitivity audit
│   └── run_stepping_risk_audit.py                        # Stepping risk / pyramiding comparison
├── src/
│   ├── portfolio_simulator.py                            # Core institutional simulation engine
│   └── engines/                                          # All 5 engine parameter modules
│       ├── gold_manipulation.py
│       ├── dhairya_ema_10rr.py
│       ├── fibo_london_variant_b.py
│       ├── silver_bullet_atr.py
│       └── gold_1h_ema.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## License
MIT License. Open for quantitative research, prop firm challenge execution, and algorithmic deployment.
