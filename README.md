# 5-Engine Multi-Asset Prop & Personal Portfolio (`Config E`, `2015–Nov 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-3%2C432-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.69-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **5-engine** multi-asset portfolio combining **Gold (`XAUUSD`)**, **Nasdaq 100 (`NQ`)**, **Germany 40 (`DAX`)**, and **S&P 500 (`SPX`)** across **`2015-01-02` to `2026-11-13`** (`11.86` years, `3,432` audited trades).

All simulations evaluate trades in **realized trade-close order (`exit_dt`)**, cap limit Take-Profits cleanly (no positive gap artifacts), enforce **FundedNext Static rules (`21`-day first payout, `14`-day biweekly cycle, `80%` profit split, `-$5,000` daily loss limit, `-$10,000` static hard floor, and full `$499` Phase 1 `+8%` / Phase 2 `+5%` re-passes)**, and have been stress-tested across **3,063 daily rolling evals** and **5,000-path trade-exact Monte Carlo** runs.

> **Data Integrity Audit Note:** Standard HistData `GRXEUR` corrupted DAX with EuroStoxx-50 prices (`3,052–4,490`) between `2020-06-15` and `2023-12`. We eliminated this bug by splicing **FXOpen clean UTC M1 DAX (`2020-02-20 → 2026-06-30`)** with **HistData (`NY → UTC`)** for `2015–2020-02` and `2026-07..11`, producing `3,401,755` continuous clean 1-minute DAX bars across all `143/143` months.

---

## ★ Final Approved Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

Continuous hourly floating-equity auditing (`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`) revealed that `3.0×` Phase 1 can spike to `-$5,398..-$6,187` intra-day floating loss against FundedNext's `-$5,000` rule. **Lowering Phase 1 to `2.25×` (or `2.0×` for zero eval fails) while keeping `2.0× P2 → 1.50× Funded` keeps every floating day safely below `-$5,000`** (`-$4,092..-$4,124` P1 max, `-$3,027` Funded max):

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk | Each of 4 EMA Engines Risk | Starting Capital / Fee Outlay |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8%` Target)** | **`2.25×`** *(or `2.00×` Zero-Fail)* | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | **`$499`** per `$100k` (**`$1,497`** for `$300k`) upfront; keep `$1,497` (`3 × $499`) buffer |
| **Phase 2 (`+5%` Target)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | `$0` extra fee on pass (`93.1%` hist & MC `P2\|P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | Hist Closed: **`$199,607`** (`$4,206/mo` on `$300k`, `86` chks) \| Float MC Med: **`$566,839` (`$3,992/mo`)** |

### Dedicated `V2b-Safe` (`2.25×/2.0× → 1.50×`) & `V2b-Ref` (`3.0×/2.5× → 1.50×`) Monte Carlo

| Blueprint | Eval Pass `10k MC` (Clean Med / Until Funded #1) | Career `5k MC` Checks (Single Check Med) | `$100k` Fees Med (`11.83y`) | `$100k` Net Med (`Mean`) | **`$300k` Net Med (`$/mo`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`V2b-FloatSafe ★`** (`2.25/2.0 → 1.50`) | `84.1%` pass \| `117.4d` clean \| **`133.3d`** w/ retries (`$499` med / `$596` mean) | **`79`** (`$2,171`) | **`$1,497`** (`$4,491` @300k) | **`$188,946`** (`$189,409`) | **`$566,839`** (**`$3,992/mo`**) |
| **`V2b-ClosedRef`** (`3.0/2.5 → 1.50`) | `75.6%` pass \| `79.7d` clean \| **`98.6d`** w/ retries (`$499` med / `$663` mean) | **`81`** (`$2,170`) | **`$1,996`** (`$5,988` @300k) | **`$194,352`** (`$194,999`) | **`$583,055`** (**`$4,106/mo`**) |

![V2b Final Blueprint Monte Carlo](artifacts/v2b_final_blueprint_monte_carlo.png)

---

## 1. The 5 Surviving Portfolio Engines (`Config E` — `3,432` Trades)

| # | Engine | Instrument | TF / Mode | Target R:R | Win Rate | Total R | PF | Sharpe | Base Risk (`1.0×`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Gold Daily Manipulation** | `XAUUSD` | Daily outside bar + `20/50` EMA; 15m limit (`72h`) | **`1:1.97 R`** | `44.0%` | **`+71.9 R`** | **`1.55`** | `0.93` | **`0.35% ($350)`** |
| **2** | **Dhairya `60/180` EMA** | `NQ` | `15m` 24h continuous Long-Only; `2×ATR` SL; `0.50 pt` friction | **`1:10.0 R`** | `13.3%` | **`+286.2 R`** | **`1.46`** | `0.84` | **`0.15% ($150)`** |
| **3** | **Gold `1H` EMA `5/35`** | `XAUUSD` | `1h` 24h continuous Long-Only; 5-bar swing SL; `$0.30/oz` friction | **`1:4.0 R`** | `24.7%` | **`+148.9 R`** | **`1.33`** | `0.81` | **`0.15% ($150)`** |
| **4** | **DAX `15m` EMA `25/40`** *(New)* | `DAX` | `15m` 24h continuous **Both-Dirs**; `2×ATR` SL; `2.0 pt` friction | **`1:8.0 R`** | `15.2%` | **`+459.6 R`** | **`1.29`** | **`1.00`** | **`0.15% ($150)`** |
| **5** | **SPX `4h` EMA `25/50`** *(New)* | `SPX500` | `4h` 24h continuous Long-Only; `2×ATR` SL; `0.60 pt` friction | **`1:6.0 R`** | `38.7%` | **`+68.8 R`** | **`1.78`** | `0.78` | **`0.15% ($150)`** |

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
| **`1.0×` Base** (`0.35% / 0.15%`) | **`$525,065`** | **`15.00%`** | **`12.42%`** | `1.21` | **`1.69`** | `2.80` |
| **`1.5×` Mild** (`0.525% / 0.225%`) | `$1,169,339` | `23.03%` | `18.12%` | `1.27` | `1.69` | `2.80` |
| **`2.0×` Little Aggressive** (`0.70% / 0.30%`) | **`$2,555,797`** | **`31.42%`** | `23.51%` | `1.34` | `1.70` | `2.81` |
| **`3.0×` Aggressive** (`1.05% / 0.45%`) | `$11,550,374` | `49.23%` | `33.38%` | `1.47` | `1.70` | `2.82` |
| **`4.0×` Super Aggressive** (`1.40% / 0.60%`) | `$48,534,881` | `68.43%` | `42.14%` | `1.62` | `1.70` | `2.83` |

- **12/12 Calendar Years Positive at `1.0× Base`:** `2015 (+9.8%)` → `2022 (+0.2%)` → `2024 (+31.9%)` → `2025 (+31.1%)` → `2026 (+11.4% YTD)`. `95/143` (`66.4%`) positive months; worst single month `-4.07%` (`2022-07`).

---

## 3. FundedNext Static Prop Performance (`$100k` & `$300k` | `21d` First / `14d` Cycle | Start in `P1` Day 1)

| Version (`P1 / P2 → Funded`) | Funded Risk (`GM / EMA`) | Hist Net (`$100k`) | Hist Monthly (`$100k` / **`$300k`**) | Checks (`Avg`) | Resets (`Fd / Ev`) | **5,000-Path MC Mean** (`$300k/mo`) | **MC `P5 → P95`** (`$100k`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1:** `2.5× / 2.0× → 1.00×` *(Safe)* | `0.35% / 0.15%` | **`$131,583`** | `$924` / **`$2,773`** | `65` (`$2,040`) | `1 / 0` | **`$127,718`** (`$2,698/mo`) | `$93,202 → $163,605` | **95.1%** |
| **V2a:** `3.0× / 2.0× → 1.25×` *(Mild+)* | `0.44% / 0.188%` | `$165,530` | `$1,163` / `$3,488` | `75` (`$2,234`) | `2 / 1` | `$161,607` (`$3,414/mo`) | `$118,095 → $205,982` | 93.5% |
| **V2b-Zero:** `2.0× / 2.0× → 1.50×` *(0-Fail)* | `0.525% / 0.225%` | `$194,425` | `$1,366` / `$4,097` | `84` (`$2,350`) | `4 / 1` | `$188,292` (`$3,978/mo`) | `$133,072 → $244,003` | 87.6% |
| **V2b-Safe:** `2.25× / 2.0× → 1.50×` ★ *(FloatSafe)* | `0.525% / 0.225%` | **`$199,607`** | `$1,402` / **`$4,206`** | `86` (`$2,356`) | `4 / 1` | **`$190,406`** (`$4,023/mo`) | `$137,023 → $246,696` | **88.4%** |
| **V2b:** `3.0× / 2.5× → 1.50×` *(Closed Ref)* | `0.525% / 0.225%` | **`$206,338`** | `$1,449` / **`$4,348`** | `89` (`$2,352`) | `4 / 1` | **`$195,750`** (`$4,136/mo`) | `$144,353 → $249,962` | **91.3%** |
| **V2c:** `3.5× / 2.5× → 1.75×` | `0.61% / 0.263%` | `$236,282` | `$1,660` / `$4,979` | `93` (`$2,578`) | `4 / 2` | `$230,224` (`$4,864/mo`) | `$170,797 → $293,975` | 88.7% |
| **V2d:** `3.5× / 2.5× → 2.00×` ★ *(Max 2×)* | `0.70% / 0.30%` | **`$279,171`** | `$1,961` / **`$5,883`** | `100` (`$2,847`) | `5 / 5` | **`$260,536`** (`$5,504/mo`) | `$191,366 → $332,530` | **84.8%** |
| *V2e:* `4.0× / 2.5× → 2.50×` | `0.875% / 0.375%` | `$339,175` | `$2,383` / `$7,148` | `106` (`$3,284`) | `10 / 7` | `$320,358` (`$6,768/mo`) | `$236,645 → $408,283` | 78.0% |
| *V2f:* `4.0× / 3.0× → 3.00×` | `1.05% / 0.45%` | `$412,266` | `$2,896` / `$8,688` | `108` (`$3,919`) | `10 / 11` | `$375,443` (`$7,932/mo`) | `$273,408 → $480,825` | 71.8% |

> **Why Asymmetric Funded Scaling Works:** FundedNext caps downside at a `$499` reset + ~`3`-month re-pass while upside is uncapped 80% biweekly payouts. Even the `P5` unluckiest MC outcome of `V2d (2.00×)` (`$191,366`) beats the `P95` luckiest outcome of `V1 (1.00×)` (`$163,605`). Above `2.00×` (`V2e–V2f`), cycling `12–18` resets degrades practical live viability.

![Final 5-Engine Equity and Payouts](artifacts/final_5engine_portfolio_equity_and_payouts.png)
![5,000-Path Prop Aggression Frontier](artifacts/prop_funded_aggression_mc_frontier.png)

---

## 4. Asymmetric `Phase 1 → Phase 2` Eval Pass Rates (`3,063` Daily Starts)

| Eval Tier (`P1 → P2`) | Full Pass (`P1+P2`) | `P1` Pass (`+8%`) | `P2` Survival (`Keep P2 \| P1`) | Median Days (`P1 + P2`) | Avg Fee / Funded Acct |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`1.0× / 1.0×` Base** | **`94.7%`** | `98.4%` | `96.3%` | `314d` (`193d + 99d`) | `$527` |
| **`2.0× P1 / 2.0× P2`** *(V2b Zero-Fail)* | **`82.2%`** | `88.1%` | **`93.3%`** | `142d` (`85d + 40d`) | **`$607`** |
| **`2.25× P1 / 2.0× P2`** *(V2b FloatSafe ★)* | **`79.0%`** | `84.8%` | **`93.1%`** | `130d` (`70d + 40d`) | **`$632`** |
| **`2.5× P1 / 2.0× P2`** *(V1 Max Safety)* | **`77.2%`** | `83.0%` | **`93.0%`** | `119d` (`62d + 40d`) | **`$646`** |
| **`3.0× P1 / 2.0× P2`** *(Best Balance)* | **`74.2%`** | `79.2%` | **`93.6%`** | `103d` (`48d + 40d`) | **`$673`** |
| **`3.0× P1 / 2.5× P2`** *(V2b Eval)* | **`71.5%`** | `79.2%` | `90.2%` | **`90d`** (`47d + 30d`) | `$698` |
| **`3.5× P1 / 2.5× P2`** *(V2d Eval)* | **`67.3%`** | `75.1%` | `89.6%` | **`79d`** (`37d + 30d`) | `$741` |
| **`4.0× P1 / 2.5× P2`** *(Fast Sprint)* | **`64.8%`** | `72.8%` | `89.1%` | **`71d`** (`33d + 30d`) | `$770` |

![Eval Scaling and 10k Monte Carlo](artifacts/config_e_eval_scaling_mc_and_equity.png)

---

## 5. Forensic Audits, Zero-Tuning Stress Tests & Darwinex Zero Benchmark

Full deep-dive in [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md):
- **Heavy Live Friction & Leave-One-Out:** Stressed spreads (`DAX 3.5 pts`, `SPX 1.0 pt`, `Core -0.05R`) keep Personal `$100k` at **`$411,772` (`12.67%` CAGR, `13.99%` DD)** and `V2b` Prop at **`$177,197`**. Dropping any single engine retains `8.70%–14.01%` CAGR and `1.49–1.60` Sharpe.
- **Reconciliation (`3,432 / 3,432` PASS) & Intrabar Audit:** `0` post-fill same-bar `SL/TP` collisions across all `3,432` trades; strictly capping NQ TP and marking `Gold 1H` timeouts to market actually **raises** Personal `1.0×` (`$545,870–$552,717`, `15.38%–15.50%` CAGR, `11.82%–11.94%` DD).
- **Alpha & Overfitting Resistance:** Newey-West HAC pure alpha **`+13.63%..+14.00%/yr` (`t = +2.68..+2.79`, `R² = 0.011–0.017`)**, **`99.4%`** positive 2,000-path bootstrap, OOS acceleration (`13.91%` IS → `14.23%` OOS1 → **`23.03%`** Forward `2025–2026`), **`$386,882` (`12.08%` CAGR)** even after deleting the Top 20 home runs, and **`13.52%` CAGR / `-6.94%` Max DD (`0/0` Prop blowns)** using completely un-tuned generic textbook EMAs (`50/150`, `10/30`, `20/50`).
- **Darwinex Zero Benchmark (`1.0×` & `1.5×`):** `1.0× Base` (`+425.07%`, `-12.42%` DD, `2.56%` 95% Monthly VaR, `-1.12%` worst day) gets **`~2.53×`** DARWIN VaR normalization boost (`1.5× Mildly Risky`: `+1,069.34%`, `-18.12%` DD, `3.83%` VaR, `-1.68%` worst day — outperforming `ThalesResearch` `-10.05%` tail day risk).

![Darwinex Comparison Tearsheet](artifacts/darwinex_comparison_tearsheet.png)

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
