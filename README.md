# 6-Engine Multi-Asset Prop & Personal Portfolio (`Config E + JPX 30m`, `2015–Nov 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-4%2C080-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.74-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **6-engine** multi-asset portfolio combining **Gold (`XAUUSD`)**, **Nasdaq 100 (`NQ`)**, **Germany 40 (`DAX`)**, **S&P 500 (`SPX`)**, and **Nikkei 225 (`JPXJPY`)** across **`2015-01-02` to `2026-11-13`** (`11.86` years, `4,080` audited trades, `+1,223.05 R`, `PF 1.35`).

All simulations evaluate trades in **realized trade-close order (`exit_dt`)**, cap limit Take-Profits cleanly (no positive gap artifacts), enforce **FundedNext Static rules (`21`-day first payout, `14`-day biweekly cycle, `80%` profit split, `-$5,000` daily loss limit, `-$10,000` static hard floor, and full `$499` Phase 1 `+8%` / Phase 2 `+5%` re-passes)**, and have been stress-tested across **3,063 daily rolling evals** and **5,000-path trade-exact Monte Carlo** runs.

> **Data Integrity Audit Note:** Standard HistData `GRXEUR` corrupted DAX with EuroStoxx-50 prices (`3,052–4,490`) between `2020-06-15` and `2023-12`. We eliminated this bug by splicing **FXOpen clean UTC M1 DAX (`2020-02-20 → 2026-06-30`)** with **HistData (`NY → UTC`)** for `2015–2020-02` and `2026-07..11`, producing `3,401,755` continuous clean 1-minute DAX bars across all `143/143` months.

---

## ★ Final Approved Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

Continuous hourly floating-equity auditing (`2015–2026`, all 6 engines) shows `3.0×` Phase 1 spikes to `-$5,117` (`-$5,048` P1) against FundedNext's `-$5,000` daily floating limit (`4` eval fails). **Lowering Phase 1 to `2.25×` (`-$4,327` max floating day drop) keeps every day safely below `-$5,000` across all `6` engines** (`0` eval fails historically, `$222,055` closed / `$222,583` 5k MC median):

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk | Each of 5 EMA Engines Risk | Starting Capital / Fee Outlay |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8%` Target)** | **`2.25×`** *(or `2.00×` `$4,327` max)* | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | **`$499`** per `$100k` (**`$1,497`** for `$300k`) upfront |
| **Phase 2 (`+5%` Target)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | `$0` extra fee on pass (`91.9%` MC `P2\|P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | Hist Closed: **`$222,055`** (`$4,680/mo` on `$300k`, `85` chks) \| 5k MC Med: **`$667,750` (`$4,702/mo`)** |

### Dedicated `V2b-FloatSafe` (`2.25×/2.0× → 1.50×`) & `V2b-Ref` (`3.0×/2.5× → 1.50×`) Monte Carlo

| Blueprint | Eval Pass `10k MC` (Clean Med / Until Funded #1) | Career `5k MC` Checks (Single Check Med) | `$100k` Fees Med (`11.83y`) | `$100k` Net Med (`Mean`) | **`$300k` Net Med (`$/mo`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`V2b-FloatSafe ★`** (`2.25/2.0 → 1.50`) | `80.9%` pass \| `95.7d` clean \| **`114.5d`** w/ retries (`$499` med / `$620` mean) | **`87`** (`$2,258`) | **`$2,495`** (`$7,485` @300k) | **`$222,583`** (`$222,892`) | **`$667,750`** (**`$4,702/mo`**) |
| **`V2b-ClosedRef`** (`3.0/2.5 → 1.50`) | `74.0%` pass \| `63.8d` clean \| **`82.6d`** w/ retries (`$499` med / `$684` mean) | **`90`** (`$2,258`) | **`$2,495`** (`$7,485` @300k) | **`$229,698`** (`$230,285`) | **`$689,095`** (**`$4,853/mo`**) |

![V2b Final Blueprint Monte Carlo](artifacts/v2b_final_blueprint_monte_carlo.png)

---

## 1. The 6 Surviving Portfolio Engines (`Config E + JPX` — `4,080` Trades)

| # | Engine | Instrument | TF / Mode | Target R:R | Win Rate | Total R | PF | Sharpe | Base Risk (`1.0×`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Gold Daily Manipulation** | `XAUUSD` | Daily outside bar + `20/50` EMA; 15m limit (`72h`) | **`1:1.97 R`** | `44.0%` | **`+71.9 R`** | **`1.55`** | `0.93` | **`0.35% ($350)`** |
| **2** | **Dhairya `60/180` EMA** | `NQ` | `15m` 24h continuous Long-Only; `2×ATR` SL; `0.50 pt` friction | **`1:10.0 R`** | `13.3%` | **`+286.2 R`** | **`1.46`** | `0.84` | **`0.15% ($150)`** |
| **3** | **Gold `1H` EMA `5/35`** | `XAUUSD` | `1h` 24h continuous Long-Only; 5-bar swing SL; `$0.30/oz` friction | **`1:4.0 R`** | `24.7%` | **`+148.9 R`** | **`1.33`** | `0.81` | **`0.15% ($150)`** |
| **4** | **DAX `15m` EMA `25/40`** | `DAX` | `15m` 24h continuous **Both-Dirs**; `2×ATR` SL; `2.0 pt` friction | **`1:8.0 R`** | `15.2%` | **`+459.6 R`** | **`1.29`** | **`1.00`** | **`0.15% ($150)`** |
| **5** | **SPX `4h` EMA `25/50`** | `SPX500` | `4h` 24h continuous Long-Only; `2×ATR` SL; `0.60 pt` friction | **`1:6.0 R`** | `38.7%` | **`+68.8 R`** | **`1.78`** | `0.78` | **`0.15% ($150)`** |
| **6** | **JPX `30m` EMA `5/15`** *(New)* | `JPXJPY` | `30m` 24h continuous Long-Only; **Pure TP/SL**; `2×ATR` SL; `10 pt` fric | **`1:10.0 R`** | `12.7%` | **`+187.8 R`** | **`1.30`** | `0.58` | **`0.15% ($150)`** |

- **Zero Nasdaq Correlation on DAX:** Monthly return correlation (`143` months) between `DAX 15m 25/40 @ 8R Both` and `NQ 60/180` is **`+0.008`**. During `2022`'s bear market when `NQ` lost `-21.6 R`, `DAX 15m` returned **`+26.3 R`**.
- **Blind Zero-Peeking Plateau Validation:**
  - `DAX 15m Both` (`Fast 20–35 × Slow 35–50 × RR 6–10`, `45` cells): **`91.1%`** profitable in `IS (2015–20)`, **`100.0%`** (`45/45`) in blind `OOS1 (2021–24)`, **`77.8%`** in blind `Forward (2025–26)`. Zero-peeking smoothed-IS selection (`35/40 @ 8R`) won `100%` of neighbors in `OOS1` (`Med PF 1.16`) and `67%` in `Forward` (`Med PF 1.07`).
  - `SPX 4h Long-Only` (`Fast 20–35 × Slow 40–60 × RR 4–6`, `48` cells): **`100.0%`** profitable in `IS`, **`100.0%`** in blind `OOS1`, **`75.0%`** in blind `Forward (2025–26)`.

![DAX 12-Year Heatmap](artifacts/dax_ema_rr_master_heatmap_matrix.png)
![SPX 12-Year Heatmap](artifacts/spx_ema_rr_master_heatmap_matrix.png)

---

## 2. Personal `$100,000` Compounding Performance (`2015–Nov 2026`, `exit_dt`)

| Risk Tier (`Gold Manip / EMA`) | Ending `$100k` Equity | CAGR | Max DD | Calmar | Daily Sharpe | Daily Sortino |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** (`0.35% / 0.15%`) | **`$689,184`** | **`17.67%`** | **`11.81%`** | `1.50` | **`1.74`** | `3.03` |
| **`1.5×` Mild** (`0.525% / 0.225%`) | **`$1,745,901`** | **`27.26%`** | `17.32%` | `1.57` | `1.74` | `3.03` |
| **`2.0×` Little Aggressive** (`0.70% / 0.30%`) | `$4,320,449` | `37.36%` | `22.58%` | `1.65` | `1.74` | `3.04` |
| **`3.0×` Aggressive** (`1.05% / 0.45%`) | `$24,686,028` | `59.10%` | `32.34%` | `1.83` | `1.74` | `3.05` |
| **`4.0×` Super Aggressive** (`1.40% / 0.60%`) | `$128,806,895` | `82.87%` | `41.12%` | `2.02` | `1.75` | `3.07` |

- **11/12 Calendar Years Positive at `1.0× Base`:** `2015 (+11.7%)` → `2022 (-3.4%)` → `2024 (+36.8%)` → `2025 (+37.1%)` → `2026 (+15.6% YTD)`. `96/143` (`67.1%`) positive months.

---

## 3. FundedNext Static Prop Performance (`$100k` & `$300k` | `21d` First / `14d` Cycle | Start in `P1` Day 1)

| Version (`P1 / P2 → Funded`) | Funded Risk (`GM / EMA`) | Hist Net (`$100k`) | Hist Monthly (`$100k` / **`$300k`**) | Checks (`Avg`) | Resets (`Fd / Ev`) | **5,000-Path MC Mean** (`$300k/mo`) | **MC `P5 → P95`** (`$100k`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1:** `2.5× / 2.0× → 1.00×` *(Safe Base)* | `0.35% / 0.15%` | **`$154,931`** | `$1,088` / **`$3,265`** | `74` (`$2,107`) | `1 / 0` | **`$151,198`** (`$3,194/mo`) | `$111,146 → $192,584` | **95.0%** |
| **V2a:** `3.0× / 2.0× → 1.25×` *(Mild+)* | `0.44% / 0.188%` | `$194,465` | `$1,366` / `$4,098` | `84` (`$2,333`) | `2 / 0` | `$190,863` (`$4,032/mo`) | `$140,971 → $242,128` | 92.7% |
| **V2b-Zero:** `2.0× / 2.0× → 1.50×` *(0-Fail)* | `0.525% / 0.225%` | `$222,055` | `$1,560` / `$4,680` | `85` (`$2,648`) | `4 / 1` | `$221,772` (`$4,685/mo`) | `$158,311 → $284,514` | 86.1% |
| **V2b-Safe:** `2.25× / 2.0× → 1.50×` ★ *(FloatSafe)* | `0.525% / 0.225%` | **`$222,055`** | `$1,560` / **`$4,680`** | `85` (`$2,648`) | `5 / 0` | **`$224,220`** (`$4,737/mo`) | `$163,418 → $288,212` | **87.0%** |
| **V2b:** `3.0× / 2.5× → 1.50×` *(Closed Ref)* | `0.525% / 0.225%` | **`$237,632`** | `$1,669` / **`$5,008`** | `92` (`$2,615`) | `4 / 1` | **`$231,295`** (`$4,887/mo`) | `$171,046 → $293,744` | **90.0%** |
| **V2c:** `3.5× / 2.5× → 1.75×` | `0.61% / 0.263%` | `$278,119` | `$1,954` / `$5,861` | `100` (`$2,826`) | `6 / 2` | `$271,699` (`$5,740/mo`) | `$204,134 → $341,525` | 87.2% |
| **V2d:** `3.5× / 2.5× → 2.00×` ★ *(Max 2×)* | `0.70% / 0.30%` | **`$322,466`** | `$2,265` / **`$6,796`** | `106` (`$3,094`) | `5 / 5` | **`$307,663`** (`$6,500/mo`) | `$228,698 → $390,222` | **83.2%** |
| *V2e:* `4.0× / 2.5× → 2.50×` | `0.875% / 0.375%` | `$400,854` | `$2,816` / `$8,447` | `113` (`$3,627`) | `10 / 7` | — | — | 73.8% |
| *V2f:* `4.0× / 3.0× → 3.00×` | `1.05% / 0.45%` | `$468,331` | `$3,290` / `$9,869` | `105` (`$4,574`) | `14 / 9` | — | — | 66.6% |

> **Why Asymmetric Funded Scaling Works:** FundedNext caps downside at a `$499` reset + ~`3`-month re-pass while upside is uncapped 80% biweekly payouts. Even the `P5` unluckiest MC outcome of `V2d (2.00×)` (`$191,366`) beats the `P95` luckiest outcome of `V1 (1.00×)` (`$163,605`). Above `2.00×` (`V2e–V2f`), cycling `12–18` resets degrades practical live viability.

![Final 5-Engine Equity and Payouts](artifacts/final_5engine_portfolio_equity_and_payouts.png)
![6-Engine Equity & Prop Cashflow](artifacts/config_e_plus_jpx30m_6engine_audit.png)
![JPX 30m Pure TP/SL Heatmap](artifacts/jpx_pure_tpsl_top5_heatmap.png)

---

## 4. Asymmetric `Phase 1 → Phase 2` Eval Pass Rates (`3,063` Daily Starts)

| Eval Tier (`P1 → P2`) | Full Pass (`P1+P2`) | `P1` Pass (`+8%`) | `P2` Survival (`Keep P2 \| P1`) | Median Days (`P1 + P2`) | Avg Fee / Funded Acct |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`1.0× / 1.0×` Base** | **`96.3%`** | `99.1%` | `97.2%` | `285d` (`171d + 71d`) | `$518` |
| **`2.0× P1 / 2.0× P2`** *(V2b Zero-Fail)* | **`77.4%`** | `86.2%` | `89.8%` | `124d` (`69d + 31d`) | **`$645`** |
| **`2.25× P1 / 2.0× P2`** *(FINAL FloatSafe ★)* | **`74.8%`** | `83.2%` | `89.8%` | **`108d`** (`60d + 31d`) | **`$667`** |
| **`2.5× P1 / 2.0× P2`** *(V1 Max Safety)* | **`72.4%`** | `80.0%` | **`90.5%`** | `98d` (`51d + 31d`) | `$689` |
| **`3.0× P1 / 2.0× P2`** *(Sweet Spot)* | **`69.5%`** | `76.4%` | `91.0%` | `87d` (`41d + 32d`) | `$718` |
| **`3.0× P1 / 2.5× P2`** *(V2b ClosedRef)* | **`67.7%`** | `76.5%` | `88.5%` | **`77d`** (`42d + 26d`) | `$737` |
| **`3.5× P1 / 2.5× P2`** *(V2d Eval)* | **`63.5%`** | `72.0%` | `88.2%` | **`69d`** (`35d + 25d`) | `$786` |
| **`4.0× P1 / 2.5× P2`** *(Fast Sprint)* | **`60.4%`** | `68.4%` | `88.3%` | **`63d`** (`31d + 25d`) | `$826` |

---

## 5. Forensic Audits, Live Friction & Darwinex Zero Benchmark

Full deep-dive in [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md):
- **Heavy Live Friction & Leave-One-Out (`6-Engine`):** Stressed spreads (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`) keep Personal `$100k` at **`$500,808` (`14.55%` CAGR, `13.66%` DD)**, `V1` Prop at **`$130,475`**, and `V2b` Prop at **`$201,434`**. Dropping any single engine retains `11.22%–16.66%` CAGR and `1.50–1.69` Sharpe.
- **Home-Run Outlier Removal & OOS Splits:** Deleting Top `20` wins retains **`$507,810` (`14.68%` CAGR, `1.51` Sharpe)**; chronological splits accelerate from **`15.95%` IS (`2015–20`)** → **`15.61%` OOS1 (`2021–24`)** → **`27.91%` Forward (`2025–26`, `-4.82%` DD, `2.59` Sharpe)**.
- **Darwinex Zero Benchmark (`1.0×` & `1.5×`):** `1.0× Base` (`+589.18%`, `-11.81%` DD, `2.92%` 95% Monthly VaR, `-1.32%` worst day) gets **`~2.23×`** DARWIN VaR normalization boost (`1.5× Mildly Risky`: `+1,645.90%`, `-17.32%` DD, `4.36%` VaR, `-1.98%` worst day).

---

## 6. Reproducing Every Result

```bash
pip install -r requirements.txt
python scripts/run_full_portfolio_audit.py     # Personal 1x-4x + FundedNext V1-V2f (21d/14d)
python scripts/run_monthly_ledger.py           # Full 2015-2026 monthly Personal & Prop grids
python scripts/run_monte_carlo_evals.py        # 3,063 daily evals + 10k V2b/FloatSafe MC + 5k MC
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
