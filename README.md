# Master Trio Core: Audited Multi-Asset Portfolio (`2015–Oct 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-1%2C538-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.37-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **3-engine** multi-asset portfolio combining **Gold (XAUUSD)** and **Nasdaq 100 (NQ)** continuously across **`2015-01-01` to `2026-10-02`** (`11.73` years).

All simulations in this repository are evaluated on **realized trade-close order (`exit_dt`)**, include native per-trade execution friction, and enforce **real `$90,000` Static Max DD hard breaches** (requiring a `$499` reset and full Phase 1 `+8%` / Phase 2 `+5%` re-pass before funded payouts resume). Previously tested intraday NQ strategies (`Fibo London Variant B` and `Silver Bullet AM+PM`) failed zero-lookahead + native-friction audits and have been **permanently removed** from the active codebase.

---

## 1. Executive Summary (`2015-01-08` to `2026-10-02`, `11.73` Yrs)

| Dimension | Personal Account (`$100k` Compounding) | Single `$100k` FundedNext Static | Max `$300k` FundedNext Allocation |
| :--- | :---: | :---: | :---: |
| **Capital at Risk** | `$100,000` cash | `$499` initial + `$499` Oct 2022 reset | `$1,497` initial + `$1,497` reset |
| **Net Profit / Cash Wired** | **`+$142,722.62`** (`+142.7%`) | **`$69,788.82`** net (`$70,287.82` gross) | **`$209,366.47`** net (`$210,863.46` gross) |
| **Ending Equity / Checks** | **`$242,722.62`** ending balance | **`37` Payout Checks** (`$1,899.67` avg) | **`111` Payout Checks** (`$5,699` avg batch) |
| **Annualized CAGR / Mo Avg** | **`7.85%` CAGR** | **`$495.73 / month`** (`142`-mo avg) | **`$1,487.19 / month`** (`142`-mo avg) |
| **Daily Sharpe / Sortino** | **`1.37` Sharpe / `1.91` Sortino** | — | — |
| **Historical Max Drawdown** | **`9.76%`** (Calmar **`0.80`**) | **`$89,875.75`** (`1` Oct 2022 breach) | **`1` breach** (re-passed by May 2024) |
| **Strict Zero-Breach Sizing** | `0.30% / 0.13% / 0.13%` | **`$91,263`** min (**`0` breaches**, `34` chks, `$64,110`) | **`0` breaches** (`$192,331`) |
| **Prop Eval Pass Rate (`1,000` MC)** | — | **`99.1%`** (`1.0x`) / **`94.9%`** (`1.5x`) | **`99.1%`** (`1.0x`) / **`94.9%`** (`1.5x`) |

![Master 12-Year Equity Curve](artifacts/master_12year_portfolio_equity_curve_2015_2026.png)

---

## 2. Active Surviving Engines (`1,538` Trades) & Removed Strategies

### Active 3-Engine Core (`0.35% / 0.15% / 0.15%` Risk Weights)

| Engine | Instrument | Timeframe / Mechanics | Target R:R | Win Rate | Total R | PF | t-stat (`p-val`) | `2025–26` OOS | Risk / Trade (`$100k`) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Gold Daily Manipulation** | XAUUSD | Daily outside bar + 20/50 EMA filter; 50% midpoint 15m limit fill (`72h`) | **`1:1.97 R`** | `44.0%` | **`+71.9 R`** | **`1.55`** | `+3.18` (`0.0008`) | `26` tr (**`+18.5 R`**) | **`0.35% ($350)`** |
| **2. Dhairya 60/180 EMA** | NQ | 15m 24h continuous Long-Only `60/180` crossover; `2×ATR` SL; `0.50 pt` friction | **`1:10.0 R`** | `13.3%` | **`+286.2 R`** | **`1.46`** | `+2.90` (`0.0019`) | `106` tr (**`+32.2 R`**) | **`0.15% ($150)`** |
| **3. Gold 1H EMA 5/35** | XAUUSD | 1H 24h continuous Long-Only `5/35` crossover; 5-bar swing SL (min `$2`); `$0.30/oz` friction | **`1:4.0 R`** | `24.7%` | **`+148.9 R`** | **`1.33`** | `+2.79` (`0.0027`) | `96` tr (**`+49.1 R`**) | **`0.15% ($150)`** |

### Clean Daily Cross-Correlation (`2015–Oct 2026`)

| Engine | Dhairya 60/180 EMA 10RR | Gold 1H EMA 5/35 4RR | Gold Manipulation |
| :--- | :---: | :---: | :---: |
| **Dhairya 60/180 EMA 10RR** | `1.000` | `+0.038` | `+0.010` |
| **Gold 1H EMA 5/35 4RR** | `+0.038` | `1.000` | `-0.014` |
| **Gold Manipulation** | `+0.010` | `-0.014` | `1.000` |

![Strategy Cross-Correlation Matrix](artifacts/strategy_cross_correlation_matrix.png)

### Permanently Removed Strategies (Exposed by Consistent Audit)
When re-audited on unified continuous `2015–Oct 2026` 1m NQ data with zero intra-bar lookahead and explicit spread/commission deductions, the following strategies failed and were removed from the repo:
- **Fibo 50-pt NY Open (`09:30 EST`):** `-123.4 R` (`21.5%` WR) — market-open whipsaw.
- **Fibo London Variant B (`02:30 EST`):** **`-458.9 R`** (`4,585` trades, `PF 0.86`, `t = -4.75`) once realistic `0.50 pt` NQ friction was applied (even `0.25 pt` turned it negative).
- **Silver Bullet AM+PM (`10:00` & `14:00`):** **`-278.3 R`** (`3,278` trades, `PF 0.84`, `t = -4.87`) once the prior script's same-bar intra-candle lookahead (`98` fake `100% WR` instant wins) was fixed to `entry_bar + 1` and `0.75 pt` friction applied.

---

## 3. FundedNext `$100k` Static DD: Monthly Cash Payouts (`2015–2026`)

Simulated with **2% Continuous Rinsing (`$102,000` trigger, `80%` split)** and strict **`<= $90,000` Hard Breach → `$499` Reset → `P1 (+8%)` / `P2 (+5%)` Re-Pass**:
- **Full `142`-Month Net Average:** **`$491.47 / mo`** (`$100k`) | **`$1,474.41 / mo`** (`$300k`) *(post-recovery May 2024–Oct 2026 avg: `$889/mo` on `$100k` / `$2,668/mo` on `$300k`)*.
- **Monthly Returns & Drawdown Stats (`142` Months):** `58.5%` winning months | Mean **`+0.64%/mo`** | Best **`+6.09%`** (`Jul 2024`) | Worst **`-2.37%`** (`Sep 2022`) | Worst intra-month DD **`-2.70%`**.

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year Net (`$100k`) | Year Net (`$300k`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | `$0` | `$0` | `$0` | **+$1,971** | **+$1,959** | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | **$3,930** | **$11,790** |
| **2016** | `$0` | `$0` | **+$1,700** | **+$1,801** | `$0` | **+$1,762** | `$0` | **+$1,925** | `$0` | `$0` | `$0` | `$0` | **$7,187** | **$21,562** |
| **2017** | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | **+$2,153** | `$0` | `$0` | **$2,153** | **$6,458** |
| **2018** | **+$3,365** | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | **+$1,866** | `$0` | **$5,231** | **$15,693** |
| **2019** | **+$3,668** | **+$1,618** | `$0` | `$0` | `$0` | **+$1,876** | **+$1,768** | `$0` | `$0` | `$0` | `$0` | `$0` | **$8,930** | **$26,791** |
| **2020** | `$0` | `$0` | `$0` | `$0` | **+$2,439** | **+$1,628** | **+$1,997** | **+$2,095** | `$0` | `$0` | `$0` | **+$2,260** | **$10,419** | **$31,257** |
| **2021** | `$0` | `$0` | **+$2,184** | **+$1,658** | `$0` | **+$1,914** | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | **$5,756** | **$17,268** |
| **2022** | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | `$0` | **-$499** | *P1* | *P1* | **-$499** | **-$1,497** |
| **2023** | *P1* | *P1* | *P1* | *P1* | *P2* | *P2* | *P2* | *P2* | *P2* | *P2* | *P2* | *P2* | **$0** | **$0** |
| **2024** | *P2* | *P2* | *P2* | *P2* | **+$1,982** | **+$2,411** | **+$5,910** | **+$1,918** | `$0` | `$0` | `$0` | `$0` | **$12,221** | **$36,663** |
| **2025** | `$0` | `$0` | `$0` | `$0` | `$0` | **+$4,005** | `$0` | **+$1,709** | **+$1,877** | **+$1,624** | `$0` | `$0` | **$9,215** | **$27,646** |
| **2026** | **+$1,951** | `$0` | `$0` | `$0` | **+$1,622** | `$0` | `$0` | **+$1,672** | `$0` | `$0` | — | — | **$5,245** | **$15,735** |

Full monthly return + intra-month drawdown matrix: [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md).

---

## 4. Stepping Risk & Friction Stress Audits (`1,538` Trades)

- **Stepping Risk (`scripts/run_stepping_risk_audit.py`):** Static (`$242,723`, `7.85%` CAGR, `9.76%` Max DD, `0.80` Calmar) vs Two-Way Stepping (`$243,162`, `7.87%` CAGR, **`8.17%` Max DD**, `0.96` Calmar) vs Pyramiding (`$244,690`, `7.93%` CAGR, `9.64%` Max DD).
- **Extra Friction Stress (`scripts/run_friction_stress_test.py`):** Even subtracting an *extra* **`+0.08 R` (`+$19.20/trade`)** on top of native engine deductions retains **`$194,425`** Personal (`5.83%` CAGR) and **`$53,506`** Prop Net (`29` checks).

---

## 5. Overfitting & Futures Prop Compatibility (`LucidFlex 100K` Audit)

### Overfitting Transparency
1. **Gold 1H `5/35 @ 4.0RR`:** Picked #1 from a `4,459`-combination grid (`15.9%` profitable in both IS and OOS). Mitigated by a broad neighbor plateau (`Slow 25–45 @ 4R` all yield `PF 1.18–1.31` in both IS and OOS) and strong unseen `2025–2026` performance (`96` trades, `+49.1 R`).
2. **NQ `60/180 @ 10RR`:** Not grid-mined; all 10 surrounding NQ EMA pairs (`40/150` through `70/200`) stayed profitable (`PF 1.87–2.20` on RTH), and continuous 24h `60/180` gained `+32.2 R` (`106` trades) in `2025–2026`. Both EMA engines are Long-Only trend followers that benefited from the 2015–2026 secular bull tailwind.

![Gold EMA Heatmap Matrix](artifacts/gold_ema_rr_master_heatmap_matrix.png)
![Gold 1H Overfitting Validation Audit](artifacts/gold_top1_overfitting_validation_audit.png)

### Futures Prop Compatibility (`LucidFlex 100K` — Why This System Is NOT For Intraday Futures Prop)
Tested against **LucidFlex `100K`** rules (`$3,000` EOD Trailing MLL locking at `$100,100` upon payout, `$6,000` Eval w/ `40%` consistency, `5 × $200` profit days, mandatory **`4:45 PM EST` daily close-out**):
- **Intraday Flatten (`4:45 PM EST`):** Cuts Gold Manipulation to `+8.8 R` (`PF 1.10`) and Gold 1H EMA to `+19.9 R` (`PF 1.04`); only NQ `60/180` survives (`+175.4 R`, `PF 1.35`).
- **Micro Contract Floor & MLL Lock:** At `2024–2026` prices, `1 MNQ` risks `~$142`/trade (`$1,737` Max EOD DD, `0` blowouts, `$1,498` cash across 2024–26 Directly Funded, `~20` mo wait to Payout #1); `2 MNQ` (`~$284`/trade) hits `$3,473` Max EOD DD and repeatedly blows `$3,000` MLL (`$5,306` net after resets). Full Eval+Funded lifecycle yields only `+$5k–$7.3k` over `11.73` years vs **`$69,789` net on FundedNext Static**.

---

## 6. Quickstart & Repository Structure

```bash
git clone https://github.com/dhairya-motta/ema_prop_nas_gold_fundednext.git
cd ema_prop_nas_gold_fundednext
pip install -r requirements.txt

python scripts/run_full_portfolio_audit.py
python scripts/run_monthly_ledger.py
python scripts/run_monte_carlo_evals.py
python scripts/run_friction_stress_test.py
python scripts/run_stepping_risk_audit.py
```

```
ema_prop_nas_gold_fundednext/
├── artifacts/
│   ├── master_12year_portfolio_equity_curve_2015_2026.png
│   ├── strategy_cross_correlation_matrix.png
│   ├── gold_ema_rr_master_heatmap_matrix.png
│   └── gold_top1_overfitting_validation_audit.png
├── data/
│   └── master_trio_core_trades_2015_2026.parquet         # 1,538 clean zero-lookahead trades (Active Core)
├── docs/
│   ├── STRATEGY_RULES.md                                 # Active 3-engine rules & removed-strategy proof
│   ├── PROP_FIRM_POLICY.md                               # FundedNext Static rules & zero-breach alternative
│   ├── FRICTION_AND_COMMISSIONS.md                       # Spread & slippage sensitivity matrix
│   └── MONTHLY_LEDGER_2015_2026.md                       # Complete 142-month returns, DD & payouts
├── scripts/
│   ├── run_full_portfolio_audit.py                       # 11.73-year compounding, Sharpe & payout ledger
│   ├── run_monthly_ledger.py                             # 142-month FundedNext monthly breakdown
│   ├── run_monte_carlo_evals.py                          # 1,000-run Monte Carlo evaluation pass times
│   ├── run_friction_stress_test.py                       # Friction sensitivity audit
│   └── run_stepping_risk_audit.py                        # Stepping risk comparison
├── src/
│   ├── portfolio_simulator.py                            # Core exit_dt simulator w/ strict breach + re-pass
│   └── engines/
│       ├── gold_manipulation.py
│       ├── dhairya_ema_10rr.py
│       └── gold_1h_ema.py
├── .gitignore
├── requirements.txt
└── README.md
```

## License
MIT License.
