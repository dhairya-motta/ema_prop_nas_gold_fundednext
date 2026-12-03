# 7-Engine Multi-Asset Prop & Personal Portfolio (`Config E + JPX 30m + EURUSD 1H`, `2015–Nov 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-4%2C831-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.79-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **7-engine** multi-asset portfolio combining **Gold (`XAUUSD`)**, **Nasdaq 100 (`NQ`)**, **Germany 40 (`DAX`)**, **S&P 500 (`SPX`)**, **Nikkei 225 (`JPXJPY`)**, and **Euro / US Dollar (`EURUSD`)** across **`2015-01-01` to `2026-11-13`** (`11.86` years, `4,831` audited trades, `+1,317.55 R`, stressed `+1,087.15 R`).

All simulations evaluate trades in **realized trade-close order (`exit_dt`)**, cap limit Take-Profits cleanly (no positive gap artifacts), deduct realistic spread, commission (`$7/lot` Raw on Forex), and overnight triple-Wednesday swaps (`-0.70` pips/night Long, `-0.10` pips/night Short on `EURUSD`), enforce **FundedNext Static rules (`21`-day first payout, `14`-day biweekly cycle, `80%` profit split, `-$5,000` daily loss limit, `-$10,000` static hard floor, and full `$499` Phase 1 `+8%` / Phase 2 `+5%` re-passes)**, and have been stress-tested across **3,063 daily rolling evals**, **10,000-path Personal & Eval Time Monte Carlo**, and **5,000-path Prop Career Monte Carlo** runs.

> **Data Integrity Audit Note:** Standard HistData `GRXEUR` corrupted DAX with EuroStoxx-50 prices (`3,052–4,490`) between `2020-06-15` and `2023-12`. We eliminated this bug by splicing **FXOpen clean UTC M1 DAX (`2020-02-20 → 2026-06-30`)** with **HistData (`NY → UTC`)** for `2015–2020-02` and `2026-07..11`, producing `3,401,755` continuous clean 1-minute DAX bars across all `143/143` months.

---

## ★ Final Approved Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

Continuous hourly floating-equity auditing (`2015–2026`, all 7 engines) confirms **`2.25×` Phase 1 → `2.00×` Phase 2 → `1.50×` Funded keeps every day safely below FundedNext's `-$5,000` floating daily loss limit** (`MaxDayDrop -$4,327`, `P1 -$4,273`, `Funded -$3,561`, `0` daily breaches; continuous 1h net `$158,058`; closed-trade `$242,331` / 5k MC median `$240,230`):

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk | Each of 6 EMA Engines Risk | Starting Capital / Fee Outlay |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8%` Target)** | **`2.25×`** | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | **`$499`** per `$100k` (**`$1,497`** for `$300k`) upfront |
| **Phase 2 (`+5%` Target)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | `$0` extra fee on pass (`92.2%` MC `P2 \| P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | Hist Closed: **`$242,331`** (`$5,106/mo` on `$300k`, `94` chks) \| 5k MC Med: **`$714,998` (`$5,035/mo`)** |

### Dedicated `V2b-FloatSafe` (`2.25×/2.0× → 1.50×`) & `V2b-Ref` (`3.0×/2.5× → 1.50×`) Monte Carlo

| Blueprint | Eval Pass `10k MC` (Clean Med / Until Funded #1) | Career `5k MC` Checks (Single Check Med) | `$100k` Fees Med (`11.83y`) | `$100k` Net Med (`Mean`) | **`$300k` Net Med (`$/mo`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`V2b-FloatSafe ★`** (`2.25/2.0 → 1.50`) | `82.0%` pass \| `91.3d` clean \| **`107.3d`** w/ retries (`$499` med / `$610` mean) | **`93`** (`$2,223`) | **`$2,495`** (`$7,485` @300k) | **`$238,333`** (`$239,608`) | **`$714,998`** (**`$5,035/mo`**) |
| **`V2b-ClosedRef`** (`3.0/2.5 → 1.50`) | `74.6%` pass \| `59.4d` clean \| **`76.8d`** w/ retries (`$499` med / `$676` mean) | **`96`** (`$2,223`) | **`$2,495`** (`$7,485` @300k) | **`$246,157`** (`$246,635`) | **`$738,471`** (**`$5,200/mo`**) |

![V2b Final Blueprint Monte Carlo](artifacts/v2b_final_blueprint_monte_carlo.png)

---

## 1. The 7 Surviving Portfolio Engines (`4,831` Trades)

| # | Engine | Instrument | TF / Mode | Target R:R | Trades | Win Rate | Total R | Base Risk (`1.0×`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **1** | **Gold Daily Manipulation** | `XAUUSD` | Daily outside bar + `20/50` EMA; 15m limit (`72h`) | **`1:1.97 R`** | `234` | `44.0%` | **`+71.9 R`** | **`0.35% ($350)`** |
| **2** | **Dhairya `60/180` EMA** | `NQ` | `15m` 24h continuous Long-Only; `2×ATR` SL; `0.50 pt` friction | **`1:10.0 R`** | `684` | `13.3%` | **`+286.2 R`** | **`0.15% ($150)`** |
| **3** | **Gold `1H` EMA `5/35`** | `XAUUSD` | `1h` 24h continuous Long-Only; 5-bar swing SL; `$0.30/oz` friction | **`1:4.0 R`** | `620` | `24.7%` | **`+148.9 R`** | **`0.15% ($150)`** |
| **4** | **DAX `15m` EMA `25/40`** | `DE40` | `15m` 24h continuous **Both-Dirs**; `2×ATR` SL; `2.0 pt` friction | **`1:8.0 R`** | `1,752` | `15.2%` | **`+459.6 R`** | **`0.15% ($150)`** |
| **5** | **SPX `4h` EMA `25/50`** | `SPX500` | `4h` 24h continuous Long-Only; `2×ATR` SL; `0.60 pt` friction | **`1:6.0 R`** | `142` | `38.7%` | **`+68.8 R`** | **`0.15% ($150)`** |
| **6** | **JPX `30m` EMA `5/15`** | `JPXJPY` | `30m` 24h continuous Long-Only; **Pure TP/SL**; `2×ATR` SL; `10 pt` fric | **`1:10.0 R`** | `648` | `12.7%` | **`+187.8 R`** | **`0.15% ($150)`** |
| **7** | **EURUSD `1H` EMA `30/50`** *(New)* | `EURUSD` | `1h` 24h continuous **Both-Dirs**; **Pure TP/SL**; `2×ATR` SL; spread+comm+swaps | **`1:4.0 R`** | `751` | `24.1%` | **`+94.5 R`** | **`0.15% ($150)`** |

- **EURUSD Realistic Cost Audit (`PF 1.16` Net):** Gross `+151.0 R (PF 1.26)` → less `1.0 pip` spread + `$7/lot` Raw commission (`-26.7 R`) = `+124.3 R (PF 1.21)` → less overnight swaps (`3.5` avg nights, `-0.70p/nt` Long / `-0.10p/nt` Short, `3×` Wed, `-29.8 R`) = **`+94.5 R (PF 1.16)`** (`IS 1.14 / OOS1 1.13 / Fwd 1.25`).
- **Plateau Validation & Diversification:** Adding `EURUSD 1H 30/50 4RR` raises `1.0×` Personal ending equity from `$689k` → **`$791,123`**, lifts CAGR from `17.67%` → **`19.04%`**, shrinks Max DD from `-11.81%` → **`-10.06%`**, lifts Sharpe `1.74` → **`1.79`**, and eliminates `V1` resets (`1/0` → **`0/0`**).

![DAX 12-Year Heatmap](artifacts/dax_ema_rr_master_heatmap_matrix.png)
![SPX 12-Year Heatmap](artifacts/spx_ema_rr_master_heatmap_matrix.png)
![EURUSD Pure TP/SL Heatmap](artifacts/eurusd_pure_tpsl_heatmap.png)

---

## 2. Personal `$100,000` Compounding Performance (`2015–Nov 2026`, `exit_dt`)

| Risk Tier (`Gold Manip / 6 EMAs`) | Ending `$100k` Equity | CAGR | Max DD | Calmar | Daily Sharpe | Daily Sortino |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** (`0.35% / 0.15%`) | **`$791,123`** | **`19.04%`** | **`10.06%`** | `1.89` | **`1.79`** | `3.07` |
| **`1.5×` Mild** (`0.525% / 0.225%`) | **`$2,141,149`** | **`29.46%`** | `14.83%` | `1.99` | `1.79` | `3.08` |
| **`2.0×` Little Aggressive** (`0.70% / 0.30%`) | `$5,650,095` | `40.49%` | `19.41%` | `2.09` | `1.79` | `3.08` |
| **`3.0×` Aggressive** (`1.05% / 0.45%`) | `$36,503,479` | `64.42%` | `28.05%` | `2.30` | `1.80` | `3.10` |
| **`4.0×` Super Aggressive** (`1.40% / 0.60%`) | `$213,768,646` | `90.82%` | `36.17%` | `2.51` | `1.80` | `3.11` |

### Personal `$100k` Block-Bootstrap Monte Carlo (`10,000` Paths)

| Tier | Horizon | Median Equity (`P50`) | `P5 → P95` Equity | Median CAGR (`P5 → P95`) | Median Max DD (`P95` Tail) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** | `1-Yr` (`12m`) | **`$118,206`** | `$101,127 → $139,451` | **`18.21%`** (`1.1% → 39.5%`) | **`-5.38%`** (`-9.88%`) |
| **`1.0×` Base** | `5-Yr` (`60m`) | **`$232,030`** | `$164,142 → $333,054` | **`18.33%`** (`10.4% → 27.2%`) | **`-8.51%`** (`-13.72%`) |
| **`1.0×` Base** | `11.83-Yr` (`142m`) | **`$742,928`** | `$437,531 → $1,273,279` | **`18.47%`** (`13.3% → 24.0%`) | **`-10.35%`** (`-15.52%`) |
| **`1.5×` Mild** | `1-Yr` (`12m`) | **`$128,392`** | `$102,125 → $164,276` | **`28.39%`** (`2.1% → 64.3%`) | **`-7.97%`** (`-14.41%`) |
| **`1.5×` Mild** | `5-Yr` (`60m`) | **`$349,042`** | `$207,290 → $598,463` | **`28.40%`** (`15.7% → 43.0%`) | **`-12.57%`** (`-19.99%`) |
| **`1.5×` Mild** | `11.83-Yr` (`142m`) | **`$1,940,876`** | `$866,138 → $4,502,114` | **`28.48%`** (`20.0% → 38.0%`) | **`-15.10%`** (`-22.63%`) |

---

## 3. FundedNext Static Prop Performance (`$100k` & `$300k` | `21d` First / `14d` Cycle | Start in `P1` Day 1)

| Version (`P1 / P2 → Funded`) | Funded Risk (`GM / EMA`) | Hist Net (`$100k`) | Hist Monthly (`$100k` / **`$300k`**) | Checks (`Avg`) | Resets (`Fd / Ev`) | **5,000-Path MC Mean** (`$300k/mo`) | **MC `P5 → P95`** (`$100k`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1:** `2.5× / 2.0× → 1.00×` *(Safe Base)* | `0.35% / 0.15%` | **`$163,302`** | `$1,147` / **`$3,441`** | `77` (`$2,127`) | **`0 / 0`** | **`$161,892`** (`$3,420/mo`) | `$120,986 → $204,163` | **95.4%** |
| **V2a:** `3.0× / 2.0× → 1.25×` *(Mild+)* | `0.44% / 0.188%` | `$205,328` | `$1,442` / `$4,326` | `89` (`$2,318`) | `1 / 0` | `$204,496` (`$4,320/mo`) | `$153,952 → $257,311` | 93.4% |
| **V2b-Zero:** `2.0× / 2.0× → 1.50×` *(0-Fail)* | `0.525% / 0.225%` | `$241,803` | `$1,698` / `$5,095` | `94` (`$2,599`) | `3 / 1` | `$238,022` (`$5,029/mo`) | `$173,035 → $303,640` | 87.3% |
| **V2b-Safe:** `2.25× / 2.0× → 1.50×` ★ *(FloatSafe)* | `0.525% / 0.225%` | **`$242,331`** | `$1,702` / **`$5,106`** | `94` (`$2,605`) | `3 / 1` | **`$240,791`** (`$5,087/mo`) | `$177,362 → $304,782` | **88.2%** |
| **V2b:** `3.0× / 2.5× → 1.50×` *(Closed Ref)* | `0.525% / 0.225%` | **`$249,621`** | `$1,753` / **`$5,259`** | `96` (`$2,626`) | `3 / 1` | **`$247,582`** (`$5,231/mo`) | `$187,418 → $312,287` | **90.9%** |
| **V2c:** `3.5× / 2.5× → 1.75×` | `0.61% / 0.263%` | `$299,213` | `$2,101` / `$6,304` | `107` (`$2,834`) | `6 / 1` | `$290,598` (`$6,139/mo`) | `$221,372 → $361,479` | 88.3% |
| **V2d:** `3.5× / 2.5× → 2.00×` ★ *(Max 2×)* | `0.70% / 0.30%` | **`$332,686`** | `$2,336` / **`$7,009`** | `110` (`$3,070`) | `7 / 2` | **`$329,803`** (`$6,968/mo`) | `$248,091 → $413,758` | **84.3%** |
| *V2e:* `4.0× / 2.5× → 2.50×` | `0.875% / 0.375%` | `$420,610` | `$2,954` / `$8,862` | `115` (`$3,736`) | `11 / 6` | — | — | 80.6% |
| *V2f:* `4.0× / 3.0× → 3.00×` | `1.05% / 0.45%` | `$500,467` | `$3,515` / `$10,544` | `116` (`$4,431`) | `15 / 11` | — | — | 71.9% |

---

## 4. Asymmetric `Phase 1 → Phase 2` Eval Pass Rates (`3,063` Daily Starts)

| Eval Tier (`P1 → P2`) | Full Pass (`P1+P2`) | `P1` Pass (`+8%`) | `P2` Survival (`Keep P2 \| P1`) | Median / Mean Days | Passed / Mo *(1/day)* | Avg Fee / Funded Acct |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0× / 1.0×` Base** | **`98.0%`** (`2,779/2,835`) | `99.7%` | `98.3%` | `269d` (`166d + 69d`) / `293.2d` | **`19.7/mo`** | **`$509`** |
| **`2.0× P1 / 2.0× P2`** *(V2b Zero-Fail)* | **`78.0%`** (`2,300/2,947`) | `86.1%` | `90.7%` | `111d` (`67d + 26d`) / `124.8d` | `16.3/mo` | `$639` |
| **`2.25× P1 / 2.0× P2`** *(FINAL FloatSafe ★)* | **`76.2%`** (`2,251/2,954`) | `84.1%` | `90.7%` | **`100d`** (`59d + 26d`) / `113.1d` | **`16.0/mo`** | **`$655`** |
| **`2.5× P1 / 2.0× P2`** *(V1 Max Safety)* | **`73.8%`** (`2,183/2,956`) | `81.5%` | `90.6%` | `91d` (`51d + 26d`) / `102.8d` | `15.5/mo` | `$676` |
| **`3.0× P1 / 2.0× P2`** *(Sweet Spot)* | **`69.0%`** (`2,056/2,980`) | `76.1%` | `90.7%` | `81d` (`40d + 30d`) / `90.8d` | `14.6/mo` | `$723` |
| **`3.0× P1 / 2.5× P2`** *(V2b ClosedRef)* | **`67.7%`** (`2,023/2,990`) | `76.2%` | `88.8%` | `72d` (`40d + 22d`) / `82.8d` | `14.3/mo` | `$738` |
| **`3.5× P1 / 2.5× P2`** *(V2d Eval)* | **`62.7%`** (`1,888/3,009`) | `70.2%` | `89.4%` | `65d` (`33d + 23d`) / `74.3d` | `13.4/mo` | `$795` |
| **`4.0× P1 / 2.5× P2`** *(Fast Sprint)* | **`58.6%`** (`1,775/3,028`) | `65.8%` | `89.1%` | `58d` (`28d + 24d`) / `67.3d` | `12.6/mo` | `$851` |

---

## 5. Forensic Audits, Live Friction & Darwinex Zero Benchmark

Full deep-dive in [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md):
- **Heavy Live Friction & Leave-One-Out (`7-Engine`):** Stressed spreads (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`, `EURUSD` heavy friction) keep Personal `$100k` at **`$547,102` (`15.40%` CAGR, `12.03%` DD)**, `V1` Prop at **`$139,781`**, and `V2b` Prop at **`$210,746`**. Dropping any single engine retains `12.51%–18.02%` CAGR and `1.56–1.74` Sharpe.
- **Home-Run Outlier Removal & OOS Splits:** Deleting Top `20` wins retains **`$582,921` (`16.02%` CAGR, `1.58` Sharpe)**; chronological splits accelerate from **`17.18%` IS (`2015–20`)** → **`16.79%` OOS1 (`2021–24`)** → **`30.21%` Forward (`2025–26`, `-4.32%` DD, `2.63` Sharpe)**.
- **Darwinex Zero Benchmark (`1.0×` & `1.5×`):** `1.0× Base` (`+691.12%`, `-10.06%` DD, `2.83%` 95% Monthly VaR, `-1.49%` worst day) gets **`~2.29×`** DARWIN VaR normalization boost (`1.5× Mildly Risky`: `+2,041.15%`, `-14.83%` DD, `4.23%` VaR, `-2.22%` worst day).

---

## 6. Reproducing Every Result

```bash
pip install -r requirements.txt
python scripts/run_full_portfolio_audit.py     # Personal 1x-4x + FundedNext V1-V2f (21d/14d)
python scripts/run_monthly_ledger.py           # Full 2015-2026 monthly Personal & Prop grids
python scripts/run_monte_carlo_evals.py        # 3,063 daily evals + 10k Personal/Eval MC + 5k Prop MC
python scripts/run_friction_stress_test.py     # Heavy live friction stress + Leave-One-Out
python scripts/run_stepping_risk_audit.py      # Static vs Pyramiding vs Two-Way Stepping
python scripts/run_forensic_robustness_audit.py # Streaks, Outlier Removal, OOS & Darwinex metrics
```

### Detailed Documentation
- Forensic Audits, Zero-Tuning Proof & Darwinex Zero: [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md)
- Strategy Specs & Blind Plateau Proofs: [`docs/STRATEGY_RULES.md`](docs/STRATEGY_RULES.md)
- Friction, Slippage & Leave-One-Out Audits: [`docs/FRICTION_AND_COMMISSIONS.md`](docs/FRICTION_AND_COMMISSIONS.md)
- FundedNext `21d/14d` Policy, `V1–V2f` & Evals: [`docs/PROP_FIRM_POLICY.md`](docs/PROP_FIRM_POLICY.md)
- Full 143-Month Personal & Prop Ledgers: [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md)
