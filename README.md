# 8-Engine Multi-Asset Prop & Personal Portfolio (`Config E + JPX 30m + EURUSD 1H + NQ 4H BB Mean Reversion`, `2015–Nov 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-5%2C036-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.88-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **8-engine** multi-asset portfolio combining **7 Trend & Manipulation engines** + **1 Range-Regime Mean Reversion engine** across **Gold (`XAUUSD`)**, **Nasdaq 100 (`NQ`)**, **Germany 40 (`DAX`)**, **S&P 500 (`SPX`)**, **Nikkei 225 (`JPXJPY`)**, and **Euro / US Dollar (`EURUSD`)** across **`2015-01-01` to `2026-11-13`** (`11.86` years, `5,036` audited trades, `+1,401.92 R`, stressed `+1,161.28 R`).

All simulations evaluate trades in **realized trade-close order (`exit_dt`)**, cap limit Take-Profits cleanly (no positive gap artifacts), deduct realistic spread, commission (`$7/lot` Raw on Forex), and overnight triple-Wednesday swaps (`-0.70` pips/night Long, `-0.10` pips/night Short on `EURUSD`), enforce **FundedNext Static rules (`21`-day first payout, `14`-day biweekly cycle, `80%` profit split, `-$5,000` daily loss limit, `-$10,000` static hard floor, and full `$499` Phase 1 `+8%` / Phase 2 `+5%` re-passes)**, and have been stress-tested across **3,063 daily rolling evals**, **10,000-path Personal & Eval Time Monte Carlo**, and **5,000-path Prop Career Monte Carlo** runs.

> **Data Integrity Audit Note:** Standard HistData `GRXEUR` corrupted DAX with EuroStoxx-50 prices (`3,052–4,490`) between `2020-06-15` and `2023-12`. We eliminated this bug by splicing **FXOpen clean UTC M1 DAX (`2020-02-20 → 2026-06-30`)** with **HistData (`NY → UTC`)** for `2015–2020-02` and `2026-07..11`, producing `3,401,755` continuous clean 1-minute DAX bars across all `143/143` months.

---

## ★ Final Approved Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

Continuous hourly floating-equity auditing (`2015–2026`, all 8 engines) confirms **`2.25×` Phase 1 → `2.00×` Phase 2 → `1.50×` Funded keeps every day safely below FundedNext's `-$5,000` floating daily loss limit** (`MaxDayDrop -$4,317`, `P1 -$4,273`, `Funded -$3,561`, `0` P1 eval fails; continuous 1h net `$157,636`; closed-trade `$258,239` / 5k MC median `$254,808`):

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk | Each of 7 EMA / MR Engines Risk | Starting Capital / Fee Outlay |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8%` Target)** | **`2.25×`** | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | **`$499`** per `$100k` (**`$1,497`** for `$300k`) upfront |
| **Phase 2 (`+5%` Target)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | `$0` extra fee on pass (`92.9%` MC `P2 \| P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | Hist Closed: **`$258,239`** (`$5,441/mo` on `$300k`, `96` chks) \| 5k MC Med: **`$759,719` (`$5,350/mo`)** |

### Dedicated `V2b-FloatSafe` (`2.25×/2.0× → 1.50×`) & `V2b-Ref` (`3.0×/2.5× → 1.50×`) Monte Carlo

| Blueprint | Eval Pass `10k MC` (Clean Med / Until Funded #1) | Career `5k MC` Checks (Single Check Med) | `$100k` Fees Med (`11.83y`) | `$100k` Net Med (`Mean`) | **`$300k` Net Med (`$/mo`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`V2b-FloatSafe ★`** (`2.25/2.0 → 1.50`) | `83.7%` pass \| `89.9d` clean \| **`103.6d`** w/ retries (`$499` med / `$597` mean) | **`98`** (`$2,228`) | **`$1,996`** (`$5,988` @300k) | **`$253,240`** (`$253,963`) | **`$759,719`** (**`$5,350/mo`**) |
| **`V2b-ClosedRef`** (`3.0/2.5 → 1.50`) | `75.8%` pass \| `59.4d` clean \| **`75.4d`** w/ retries (`$499` med / `$664` mean) | **`101`** (`$2,228`) | **`$2,495`** (`$7,485` @300k) | **`$259,745`** (`$260,376`) | **`$779,236`** (**`$5,488/mo`**) |

![V2b Final Blueprint Monte Carlo](artifacts/v2b_final_blueprint_monte_carlo.png)

---

## 1. The 8 Surviving Portfolio Engines (`5,036` Trades)

| # | Engine | Instrument | TF / Mode | Target R:R | Trades | Win Rate | Total R | Base Risk (`1.0×`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **1** | **Gold Daily Manipulation** | `XAUUSD` | Daily outside bar + `20/50` EMA; 15m limit (`72h`) | **`1:1.97 R`** | `234` | `44.0%` | **`+71.9 R`** | **`0.35% ($350)`** |
| **2** | **Dhairya `60/180` EMA** | `NQ` | `15m` 24h continuous Long-Only; `2×ATR` SL; `0.50 pt` fric | **`1:10.0 R`** | `684` | `13.3%` | **`+286.2 R`** | **`0.15% ($150)`** |
| **3** | **Gold `1H` EMA `5/35`** | `XAUUSD` | `1h` 24h continuous Long-Only; 5-bar swing SL; `$0.30/oz` | **`1:4.0 R`** | `620` | `24.7%` | **`+148.9 R`** | **`0.15% ($150)`** |
| **4** | **DAX `15m` EMA `25/40`** | `DE40` | `15m` 24h continuous **Both-Dirs**; `2×ATR` SL; `2.0 pt` fric | **`1:8.0 R`** | `1,752` | `15.2%` | **`+459.6 R`** | **`0.15% ($150)`** |
| **5** | **SPX `4h` EMA `25/50`** | `SPX500` | `4h` 24h continuous Long-Only; `2×ATR` SL; `0.60 pt` fric | **`1:6.0 R`** | `142` | `38.7%` | **`+68.8 R`** | **`0.15% ($150)`** |
| **6** | **JPX `30m` EMA `5/15`** | `JPXJPY` | `30m` 24h continuous Long-Only; **Pure TP/SL**; `10 pt` fric | **`1:10.0 R`** | `648` | `12.7%` | **`+187.8 R`** | **`0.15% ($150)`** |
| **7** | **EURUSD `1H` EMA `30/50`** | `EURUSD` | `1h` 24h continuous **Both-Dirs**; **Pure TP/SL**; Raw+Swaps | **`1:4.0 R`** | `751` | `24.1%` | **`+94.5 R`** | **`0.15% ($150)`** |
| **8** | **NQ `4H` BB `25/2.5` + `ADX<25`** *(MR)* | `NQ` | `4h` 24h **Both-Dirs Mean Reversion**; `2.5×ATR` SL; `0.50 pt` | **`1:3.0 R`** | `205` | `35.6%` | **`+84.4 R`** | **`0.15% ($150)`** |

- **Uncorrelated Mean Reversion Edge (`Engine 8`):** Only fires when `Wilder ADX(14) < 25` (non-trending consolidation) and `4H Close` extends outside `±2.50σ` Bollinger Band(`25`), catching `3.0R` box rotations (`PF 1.63`: `IS 1.68 / Blind OOS1 1.33 / Forward 2.14`). **`20/49` (`40.8%`)** of the `Length 10–50 × StdDev 1.5–3.0` grid stays 3-way green (`Med PF 1.28`), with monthly correlation `~0.00` to `NQ 60/180`.

![DAX 12-Year Heatmap](artifacts/dax_ema_rr_master_heatmap_matrix.png)
![EURUSD Pure TP/SL Heatmap](artifacts/eurusd_pure_tpsl_heatmap.png)
![NQ Mean Reversion 3-Way Plateaus](artifacts/nq_mean_reversion_3way_plateaus.png)

---

## 2. Personal `$100,000` Compounding Performance (`2015–Nov 2026`, `exit_dt`)

| Risk Tier (`Gold Manip / 7 EMAs & MR`) | Ending `$100k` Equity | CAGR | Max DD | Calmar | Daily Sharpe | Daily Sortino |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** (`0.35% / 0.15%`) | **`$897,060`** | **`20.31%`** | **`10.62%`** | `1.91` | **`1.88`** | `3.24` |
| **`1.5×` Mild** (`0.525% / 0.225%`) | **`$2,583,599`** | **`31.53%`** | `15.66%` | `2.01` | `1.89` | `3.24` |
| **`2.0×` Little Aggressive** (`0.70% / 0.30%`) | `$7,251,759` | `43.48%` | `20.52%` | `2.12` | `1.89` | `3.25` |
| **`3.0×` Aggressive** (`1.05% / 0.45%`) | `$52,938,192` | `69.65%` | `29.68%` | `2.35` | `1.89` | `3.27` |
| **`4.0×` Super Aggressive** (`1.40% / 0.60%`) | `$349,678,286` | `98.90%` | `38.09%` | `2.60` | `1.89` | `3.28` |

### Personal `$100k` Block-Bootstrap Monte Carlo (`10,000` Paths)

| Tier | Horizon | Median Equity (`P50`) | `P5 → P95` Equity | Median CAGR (`P5 → P95`) | Median Max DD (`P95` Tail) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** | `1-Yr` (`12m`) | **`$119,412`** | `$102,099 → $141,084` | **`19.41%`** (`2.1% → 41.1%`) | **`-5.25%`** (`-9.58%`) |
| **`1.0×` Base** | `5-Yr` (`60m`) | **`$244,170`** | `$172,958 → $351,616` | **`19.55%`** (`11.6% → 28.6%`) | **`-8.22%`** (`-13.13%`) |
| **`1.0×` Base** | `11.83-Yr` (`142m`) | **`$837,928`** | `$492,748 → $1,443,401` | **`19.68%`** (`14.4% → 25.3%`) | **`-9.94%`** (`-14.91%`) |
| **`1.5×` Mild** | `1-Yr` (`12m`) | **`$130,395`** | `$103,464 → $166,941` | **`30.39%`** (`3.5% → 66.9%`) | **`-7.78%`** (`-13.93%`) |
| **`1.5×` Mild** | `5-Yr` (`60m`) | **`$376,881`** | `$223,567 → $647,454` | **`30.39%`** (`17.5% → 45.3%`) | **`-12.14%`** (`-19.20%`) |
| **`1.5×` Mild** | `11.83-Yr` (`142m`) | **`$2,335,552`** | `$1,032,736 → $5,440,489` | **`30.51%`** (`21.8% → 40.2%`) | **`-14.55%`** (`-21.68%`) |

### Month-Wise Personal `$100k` Growth (`1.0×` Base & `1.5×` Mild Risky)

#### `1.0× Base` (`$100,000 → $897,060` | `20.31%` CAGR | `-10.62%` Max DD | `96/143` Positive Months)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Yr Ret** | **End Equity** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | -2.1% | +2.4% | +2.1% | +7.1% | +2.1% | -0.9% | +1.8% | +1.1% | -1.0% | +3.2% | +2.9% | -2.7% | **+16.8%** | `$116,803` |
| **2016** | -4.5% | +4.2% | +2.8% | +2.6% | +0.2% | +3.9% | +1.0% | -0.3% | -2.5% | -2.0% | +1.6% | +4.3% | **+11.6%** | `$130,390` |
| **2017** | +2.1% | -1.7% | +1.4% | -0.4% | -3.2% | +0.9% | +2.1% | +2.0% | +6.2% | +3.6% | +3.4% | -1.5% | **+15.5%** | `$150,634` |
| **2018** | +7.4% | -0.4% | -2.2% | +2.5% | -1.1% | +1.1% | -1.1% | +4.3% | +2.8% | -1.0% | +1.4% | +0.4% | **+14.7%** | `$172,748` |
| **2019** | +4.0% | +2.3% | +4.0% | +6.4% | -3.8% | +3.3% | +1.6% | -0.6% | +3.0% | +1.2% | +0.1% | +2.9% | **+26.8%** | `$218,961` |
| **2020** | +2.6% | +1.0% | -3.9% | +0.8% | +3.5% | +3.9% | +4.3% | +2.8% | -1.3% | -0.8% | +3.8% | +7.8% | **+26.8%** | `$277,748` |
| **2021** | +2.3% | +1.7% | +2.1% | -1.4% | +2.2% | -2.2% | +3.3% | +3.3% | +2.5% | -3.2% | +3.1% | -1.5% | **+12.5%** | `$312,468` |
| **2022** | +0.5% | +2.6% | +4.9% | -4.0% | -0.1% | +2.4% | -3.3% | +2.5% | **-6.2%** | -0.3% | +0.2% | -0.2% | **-1.6%** | `$307,408` |
| **2023** | +4.5% | +0.1% | +2.4% | -0.1% | +3.3% | +3.7% | +2.9% | +1.5% | +1.1% | -3.0% | +9.2% | -2.4% | **+25.0%** | `$384,195` |
| **2024** | +0.4% | -0.1% | +7.7% | -0.9% | +6.5% | +5.4% | **+12.0%** | +4.2% | +1.9% | +0.6% | -1.3% | -2.9% | **+37.8%** | `$529,417` |
| **2025** | +3.2% | -1.0% | -1.2% | +1.1% | +2.4% | +10.0% | +0.3% | +7.6% | +8.8% | +7.4% | +3.3% | -1.1% | **+48.2%** | `$784,586` |
| **2026** | +4.2% | -1.6% | -0.7% | +3.8% | +4.9% | -0.4% | -1.2% | +4.1% | -1.4% | +1.5% | +0.6% | — | **+14.3%** | **`$897,060`** |

#### `1.5× Mild Risky` (`$100,000 → $2,583,599` | `31.53%` CAGR | `-15.66%` Max DD | `96/143` Positive Months)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Yr Ret** | **End Equity** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | -3.2% | +3.5% | +3.2% | +10.8% | +3.1% | -1.3% | +2.6% | +1.7% | -1.5% | +4.9% | +4.3% | -4.0% | **+25.9%** | `$125,883` |
| **2016** | -6.6% | +6.4% | +4.3% | +3.8% | +0.3% | +5.9% | +1.5% | -0.4% | -3.7% | -3.0% | +2.4% | +6.5% | **+17.6%** | `$148,097` |
| **2017** | +3.1% | -2.6% | +2.1% | -0.7% | -4.8% | +1.4% | +3.1% | +3.0% | +9.5% | +5.4% | +5.1% | -2.3% | **+23.8%** | `$183,339` |
| **2018** | +11.3% | -0.6% | -3.3% | +3.8% | -1.6% | +1.7% | -1.7% | +6.5% | +4.2% | -1.5% | +2.1% | +0.6% | **+22.4%** | `$224,458` |
| **2019** | +6.1% | +3.5% | +6.0% | +9.7% | -5.7% | +5.0% | +2.3% | -0.9% | +4.4% | +1.8% | +0.1% | +4.3% | **+42.2%** | `$319,108` |
| **2020** | +3.9% | +1.5% | -5.9% | +1.2% | +5.3% | +5.9% | +6.5% | +4.3% | -2.0% | -1.2% | +5.7% | +11.9% | **+42.4%** | `$454,537` |
| **2021** | +3.4% | +2.6% | +3.2% | -2.1% | +3.3% | -3.2% | +4.9% | +4.9% | +3.7% | -4.7% | +4.6% | -2.3% | **+18.9%** | `$540,640` |
| **2022** | +0.8% | +3.9% | +7.4% | -6.0% | -0.2% | +3.5% | -4.9% | +3.7% | **-9.2%** | -0.5% | +0.3% | -0.4% | **-2.7%** | `$526,060` |
| **2023** | +6.7% | +0.1% | +3.6% | -0.2% | +5.0% | +5.6% | +4.3% | +2.2% | +1.7% | -4.5% | +14.1% | -3.5% | **+39.1%** | `$732,011` |
| **2024** | +0.5% | -0.1% | +11.7% | -1.3% | +9.8% | +8.2% | **+18.4%** | +6.3% | +2.8% | +0.9% | -1.9% | -4.4% | **+61.1%** | `$1,179,427` |
| **2025** | +4.8% | -1.5% | -1.8% | +1.6% | +3.6% | +15.4% | +0.5% | +11.5% | +13.4% | +11.3% | +5.0% | -1.6% | **+79.7%** | `$2,119,535` |
| **2026** | +6.3% | -2.4% | -1.1% | +5.7% | +7.4% | -0.6% | -1.8% | +6.2% | -2.0% | +2.2% | +1.0% | — | **+21.9%** | **`$2,583,599`** |

---

## 3. FundedNext Static Prop Performance (`$100k` & `$300k` | `21d` First / `14d` Cycle | Start in `P1` Day 1)

| Version (`P1 / P2 → Funded`) | Funded Risk (`GM / 7 Others`) | Hist Net (`$100k`) | Hist Monthly (`$100k` / **`$300k`**) | Checks (`Avg`) | Resets (`Fd / Ev`) | **5,000-Path MC Mean** (`$300k/mo`) | **MC `P5 → P95`** (`$100k`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1:** `2.5× / 2.0× → 1.00×` *(Safe Base)* | `0.35% / 0.15%` | **`$175,034`** | `$1,229` / **`$3,688`** | `81` (`$2,173`) | **`1 / 0`** | **`$171,337`** (`$3,620/mo`) | `$130,029 → $214,280` | **95.9%** |
| **V2a:** `3.0× / 2.0× → 1.25×` *(Mild+)* | `0.44% / 0.188%` | `$217,995` | `$1,531` / `$4,593` | `93` (`$2,355`) | `1 / 0` | `$216,106` (`$4,566/mo`) | `$164,811 → $269,575` | 94.2% |
| **V2b-Zero:** `2.0× / 2.0× → 1.50×` *(0-Fail)* | `0.525% / 0.225%` | `$255,328` | `$1,793` / `$5,379` | `96` (`$2,686`) | `4 / 0` | `$252,695` (`$5,339/mo`) | `$186,918 → $318,622` | 88.8% |
| **V2b-Safe:** `2.25× / 2.0× → 1.50×` ★ *(FloatSafe)* | `0.525% / 0.225%` | **`$258,239`** | `$1,814` / **`$5,441`** | `96` (`$2,716`) | `4 / 0` | **`$255,227`** (`$5,392/mo`) | `$190,259 → $320,718` | **89.6%** |
| **V2b:** `3.0× / 2.5× → 1.50×` *(Closed Ref)* | `0.525% / 0.225%` | **`$265,338`** | `$1,863` / **`$5,590`** | `100` (`$2,678`) | `4 / 0` | **`$261,208`** (`$5,518/mo`) | `$199,833 → $325,537` | **91.9%** |
| **V2c:** `3.5× / 2.5× → 1.75×` | `0.61% / 0.263%` | `$315,183` | `$2,214` / `$6,641` | `110` (`$2,902`) | `5 / 2` | `$306,300` (`$6,471/mo`) | `$235,508 → $378,880` | 89.4% |
| **V2d:** `3.5× / 2.5× → 2.00×` ★ *(Max 2×)* | `0.70% / 0.30%` | **`$352,804`** | `$2,478` / **`$7,433`** | `116` (`$3,084`) | `7 / 2` | **`$347,954`** (`$7,351/mo`) | `$265,669 → $431,087` | **85.7%** |
| *V2e:* `4.0× / 2.5× → 2.50×` | `0.875% / 0.375%` | `$451,533` | `$3,171` / `$9,513` | `123` (`$3,736`) | `9 / 6` | — | — | — |
| *V2f:* `4.0× / 3.0× → 3.00×` | `1.05% / 0.45%` | `$524,314` | `$3,682` / `$11,047` | `118` (`$4,549`) | `15 / 9` | — | — | — |

### Month-Wise Prop Firm Payouts (`V1 Safe Base 1.00×` & `V2b-FloatSafe 1.50×`)

#### `V1 Safe Base` (`$175,034` Net `$100k` | `$525,103` `$300k` | `81` Checks | `1 Fd / 0 Ev` Blows)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **`$100k` Net** | **`$300k` Net** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | *P1* | *P1* | *P2* | *FUND* | `$3,037` | . | `$1,623` | . | . | `$1,959` | `$2,438` | . | **`$9,057`** | `$27,171` |
| **2016** | . | . | . | `$1,811` | `$2,096` | `$2,108` | . | `$2,308` | . | . | . | . | **`$8,323`** | `$24,969` |
| **2017** | . | . | . | . | . | . | . | `$1,847` | `$3.9k(2)` | `$4.2k(2)` | `$2,789` | . | **`$12,785`** | `$38,355` |
| **2018** | `$4.7k(2)` | . | . | . | . | . | . | `$1,740` | `$1,842` | `$1,818` | . | . | **`$10,072`** | `$30,216` |
| **2019** | `$2,061` | `$1,851` | `$5.1k(2)` | `$2,259` | `$1,885` | . | `$1,938` | . | . | `$1,840` | `$2,027` | . | **`$19,003`** | `$57,010` |
| **2020** | `$2,157` | . | . | . | `$1,951` | `$1,748` | `$4.0k(2)` | `$1,636` | . | . | `$1,912` | `$6.0k(2)` | **`$19,364`** | `$58,092` |
| **2021** | `$1,767` | `$1,690` | `$1,782` | . | . | `$2,224` | . | `$2,188` | `$2,271` | . | . | . | **`$11,922`** | `$35,765` |
| **2022** | . | . | `$1,698` | `$2,220` | . | . | . | . | . | . | . | . | **`$3,918`** | `$11,754` |
| **2023** | *BLN→P2* | *FUND* | . | . | `$3.5k(2)` | `$2,663` | `$1,840` | `$1,945` | `$1,687` | . | `$3.8k(2)` | . | **`$15,455`** | `$46,366` |
| **2024** | . | . | `$3.7k(2)` | `$1,864` | `$4.0k(2)` | `$2,120` | **`$10.0k(3)`** | `$2,004` | `$3.5k(2)` | . | . | . | **`$27,232`** | `$81,697` |
| **2025** | . | . | . | . | . | `$4.2k(2)` | `$5.3k(2)` | `$5.3k(2)` | `$5.4k(2)` | `$5.5k(2)` | `$2,717` | `$2,148` | **`$30,559`** | `$91,677` |
| **2026** | `$2,173` | . | . | . | `$4.4k(2)` | . | . | `$1,733` | . | . | . | — | **`$8,341`** | `$25,024` |

#### `V2b-FloatSafe ★` (`$258,239` Net `$100k` | `$774,716` `$300k` | `96` Checks | `4 Fd / 0 Ev` Blows)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **`$100k` Net** | **`$300k` Net** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | *P1* | *P1* | *P2* | *FUND* | `$3,302` | `$2,156` | . | `$2,313` | . | `$3,215` | `$3.5k(2)` | . | **`$14,444`** | `$43,332` |
| **2016** | *BLN→P1* | *P2* | *P2* | *FUND* | `$4,726` | `$1,637` | `$2,048` | `$2,939` | . | *BLN→P1* | *P1* | *P2* | **`$11,350`** | `$34,051` |
| **2017** | *FUND* | . | `$1,760` | . | . | . | . | `$2,146` | `$4.5k(2)` | `$4.6k(2)` | `$5,975` | . | **`$18,966`** | `$56,897` |
| **2018** | `$7.0k(2)` | . | . | . | . | . | . | `$2,610` | `$3.9k(2)` | . | . | `$1,732` | **`$15,251`** | `$45,754` |
| **2019** | `$2,948` | `$5.1k(2)` | `$2,885` | `$4.3k(2)` | `$3,707` | . | `$2,678` | . | `$2,244` | . | `$2,710` | `$1,801` | **`$28,388`** | `$85,164` |
| **2020** | `$1,875` | `$1,897` | . | . | `$1,656` | `$4.2k(2)` | `$4.1k(2)` | `$2,860` | `$2,283` | . | `$2,793` | `$2,572` | **`$24,169`** | `$72,508` |
| **2021** | `$7.0k(2)` | `$3,057` | `$3.6k(2)` | . | . | `$2,387` | `$1,682` | . | `$4.3k(2)` | . | . | . | **`$22,076`** | `$66,228` |
| **2022** | . | `$2,367` | `$2,452` | . | . | . | . | . | *BLN→P1* | *P1* | *P1* | *P1* | **`$4,819`** | `$14,457` |
| **2023** | *P2* | *FUND* | . | . | `$1,875` | `$5.9k(2)` | `$2,162` | `$2,322` | `$1,666` | . | `$5.8k(2)` | . | **`$19,741`** | `$59,222` |
| **2024** | . | . | `$5.8k(2)` | `$4.0k(2)` | `$5.8k(2)` | `$5.3k(2)` | **`$13.7k(2)`** | `$2,241` | `$5.3k(2)` | `$2,175` | . | . | **`$44,367`** | `$133,102` |
| **2025** | *BLN→P2* | *P2* | *P2* | *P2* | *P2* | `$10,711` | `$2,561` | `$4.6k(2)` | `$8.5k(2)` | **`$12.5k(3)`** | `$4.0k(2)` | . | **`$42,801`** | `$128,402` |
| **2026** | `$4.3k(2)` | . | . | `$2,049` | `$4.0k(2)` | `$1,908` | . | `$2,073` | . | . | . | — | **`$14,361`** | `$43,083` |

*(Full ledgers including `V2b ClosedRef` `$265,338` and `V2d 2.00×` `$352,804` in [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md).)*

---

## 4. Asymmetric `Phase 1 → Phase 2` Eval Pass Rates (`3,063` Daily Starts) & `10k` Pass-Time MC

| Eval Tier (`P1 → P2`) | Full Pass (`P1+P2`) | `P1` Pass (`+8%`) | `P2` Survival (`Keep P2 \| P1`) | Median / Mean Days | Passed / Mo *(1/day)* | Avg Fee / Funded Acct |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0× / 1.0×` Base** | **`98.8%`** (`2,803/2,836`) | `99.8%` | `99.1%` | `258d` (`162d + 61d`) / `288.9d` | **`19.9/mo`** | **`$505`** |
| **`2.0× P1 / 2.0× P2`** *(V2b Zero-Fail)* | **`82.4%`** (`2,427/2,947`) | `88.9%` | `92.6%` | `114d` (`66d + 28d`) / `127.3d` | `17.2/mo` | `$606` |
| **`2.25× P1 / 2.0× P2`** *(FINAL FloatSafe ★)* | **`79.8%`** (`2,356/2,952`) | `85.6%` | `93.2%` | **`103d`** (`57d + 30d`) / `115.0d` | **`16.7/mo`** | **`$625`** |
| **`2.5× P1 / 2.0× P2`** *(V1 Max Safety)* | **`78.4%`** (`2,318/2,957`) | `83.5%` | **`93.9%`** | `95d` (`51d + 29d`) / `106.9d` | `16.4/mo` | `$637` |
| **`3.0× P1 / 2.0× P2`** *(Sweet Spot)* | **`72.4%`** (`2,155/2,976`) | `77.6%` | `93.4%` | `82d` (`40d + 30d`) / `94.5d` | `15.3/mo` | `$689` |
| **`3.0× P1 / 2.5× P2`** *(V2b ClosedRef)* | **`70.8%`** (`2,109/2,978`) | `77.6%` | `91.3%` | `76d` (`40d + 23d`) / `85.9d` | `15.0/mo` | `$705` |
| **`3.5× P1 / 2.5× P2`** *(V2d Eval)* | **`64.3%`** (`1,930/3,001`) | `71.4%` | `90.1%` | `68d` (`33d + 24d`) / `75.6d` | `13.7/mo` | `$776` |
| **`4.0× P1 / 2.5× P2`** *(Fast Sprint)* | **`58.4%`** (`1,764/3,019`) | `65.5%` | `89.2%` | `58d` (`27d + 25d`) / `67.2d` | `12.5/mo` | `$854` |

- **`10,000`-Path MC Eval Pass Times:**
  - **Base (`1.0× / 1.0×`):** `98.4%` first-try pass (`P1 130.4d` Med + `P2 75.4d` Med = **`236.3d` clean / `239.2d` w/ retries**, Mean fees `$507`).
  - **`V2b-FloatSafe` (`2.25× / 2.0×`):** `83.7%` first-try pass (`P1 46.4d` Med + `P2 30.4d` Med = **`89.9d` clean / `103.6d` w/ retries**, Mean fees `$597`).

---

## 5. Forensic Audits, Live Friction & Darwinex Zero Benchmark

Full deep-dive in [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md):
- **Heavy Live Friction & Leave-One-Out (`8-Engine`):** Stressed spreads (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `Core -0.05R`, `EURUSD` heavy friction, `NQ MR -0.05R`) keep Personal `$100k` at **`$610,904` (`16.48%` CAGR, `12.78%` DD)**, `V1` Prop at **`$145,876`**, and `V2b` Prop at **`$222,147`**. Dropping any single engine retains `13.71%–19.28%` CAGR and `1.68–1.84` Sharpe.
- **Home-Run Outlier Removal & OOS Splits:** Deleting Top `20` wins retains **`$660,978` (`17.25%` CAGR, `1.67` Sharpe)**; chronological splits accelerate from **`18.56%` IS (`2015–20`)** → **`17.43%` OOS1 (`2021–24`)** → **`32.57%` Forward (`2025–26`, `-4.18%` DD, `2.80` Sharpe)**.
- **Darwinex Zero Benchmark (`1.0×` & `1.5×`):** `1.0× Base` (`+797.06%`, `-10.62%` DD, `2.64%` 95% Monthly VaR, `-1.64%` worst day) gets **`~2.46×`** DARWIN VaR normalization boost (`1.5× Mildly Risky`: `+2,483.60%`, `-15.66%` DD, `3.96%` VaR, `-2.45%` worst day).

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

### Detailed Documentation & MT5 EA
- Forensic Audits, Zero-Tuning Proof & Darwinex Zero: [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md)
- Strategy Specs & Blind Plateau Proofs: [`docs/STRATEGY_RULES.md`](docs/STRATEGY_RULES.md)
- Friction, Slippage & Leave-One-Out Audits: [`docs/FRICTION_AND_COMMISSIONS.md`](docs/FRICTION_AND_COMMISSIONS.md)
- FundedNext `21d/14d` Policy, `V1–V2f` & Evals: [`docs/PROP_FIRM_POLICY.md`](docs/PROP_FIRM_POLICY.md)
- Full 143-Month Personal & Prop Ledgers: [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md)
- Live MetaTrader 5 EA (`8-Engine`, `0 errors/0 warnings`): [`mt5/ConfigE_8Engine_Master_EA.mq5`](mt5/ConfigE_8Engine_Master_EA.mq5)
