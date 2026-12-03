# 10-Engine Multi-Asset Prop & Personal Portfolio (`Config E + Multi-Asset Mean Reversion`, `2015–Nov 2026`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Audited Trades](https://img.shields.io/badge/audited__trades-5%2C907-green.svg)]()
[![Portfolio Sharpe](https://img.shields.io/badge/daily__sharpe-1.99-brightgreen.svg)]()
[![Daily Loss Breaches](https://img.shields.io/badge/daily__loss__breaches-0-success.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An institutional, zero-lookahead, friction-adjusted **10-engine** multi-asset portfolio combining **7 Trend & Manipulation engines** + **3 Range/Snap-Back Mean Reversion engines** across **Gold (`XAUUSD`)**, **Nasdaq 100 (`NQ`)**, **Germany 40 (`DAX`)**, **S&P 500 (`SPX`)**, **Nikkei 225 (`JPXJPY`)**, and **Euro / US Dollar (`EURUSD`)** across **`2015-01-01` to `2026-11-13`** (`11.86` years, `5,907` audited trades, `+1,533.64 R`, stressed `+1,275.09 R`).

All simulations evaluate trades in **realized trade-close order (`exit_dt`)**, cap limit Take-Profits cleanly (no positive gap artifacts), deduct realistic spread, commission (`$7/lot` Raw on Forex), and overnight triple-Wednesday swaps (`-0.70` pips/night Long, `-0.10` pips/night Short on `EURUSD`), enforce **FundedNext Static rules (`21`-day first payout, `14`-day biweekly cycle, `80%` profit split, `-$5,000` daily loss limit, `-$10,000` static hard floor, and full `$499` Phase 1 `+8%` / Phase 2 `+5%` re-passes)**, and have been stress-tested across **3,063 daily rolling evals**, **10,000-path Personal & Eval Time Monte Carlo**, **5,000-path Prop Career Monte Carlo**, and **1-hour continuous intra-day floating equity audits**.

> **Multi-Asset Mean Reversion Scan (`16,740` Configs/Asset × `49`-Cell Plateaus):** Out of the remaining portfolio instruments, **Gold `1H` (`26/49` = `53.1%` 3-way green)** and **SPX `4H` (`13/49` = `26.5%` 3-way green)** passed both plateau validation **and** `1h` continuous floating daily DD safety (`MaxDayDrop -$4,688 < -$5,000`, `Blown 2/0` down from `3/0`). `DE40 4H` (`34.7%`) passed standalone plateaus but is held out of prop because stacking a 4th MR engine pushes `1h` daily floating DD past `-$5,000` (`-$5,052`); `JPXJPY` (`0.98` stressed median PF) and `EURUSD` (`8%–12%` swap-crushed sparse islands) were rejected.

---

## ★ Final Approved Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

Continuous hourly floating-equity auditing (`2015–2026`, all 10 engines) confirms **`2.25×` Phase 1 → `2.00×` Phase 2 → `1.50×` Funded keeps every day safely below FundedNext's `-$5,000` floating daily loss limit** (`MaxDayDrop -$4,688`, `P1 -$4,273`, `Funded -$4,049`, `0` P1 eval fails; continuous 1h net `$168,792` across `79` checks with only `2/0` blows; closed-trade `$280,882` / 5k MC median `$276,392`):

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk | Each of 9 EMA / MR Engines Risk | Starting Capital / Fee Outlay |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8%` Target)** | **`2.25×`** | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | **`$499`** per `$100k` (**`$1,497`** for `$300k`) upfront |
| **Phase 2 (`+5%` Target)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | `$0` extra fee on pass (`93.1%` MC `P2 \| P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | Hist Closed: **`$280,882`** (`$5,918/mo` on `$300k`, `104` chks) \| 5k MC Med: **`$829,175` (`$5,839/mo`)** |

### Dedicated `V2b-FloatSafe` (`2.25×/2.0× → 1.50×`) & `V2b-Ref` (`3.0×/2.5× → 1.50×`) Monte Carlo

| Blueprint | Eval Pass `10k MC` (Clean Med / Until Funded #1) | Career `5k MC` Checks (Single Check Med) | `$100k` Fees Med (`11.83y`) | `$100k` Net Med (`Mean`) | **`$300k` Net Med (`$/mo`)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`V2b-FloatSafe ★`** (`2.25/2.0 → 1.50`) | `83.7%` pass \| `82.6d` clean \| **`94.2d`** w/ retries (`$499` med / `$598` mean) | **`105`** (`$2,216`) | **`$1,996`** (`$5,988` @300k) | **`$276,392`** (`$276,763`) | **`$829,175`** (**`$5,839/mo`**) |
| **`V2b-ClosedRef`** (`3.0/2.5 → 1.50`) | `75.5%` pass \| `55.1d` clean \| **`69.6d`** w/ retries (`$499` med / `$667` mean) | **`108`** (`$2,215`) | **`$2,495`** (`$7,485` @300k) | **`$282,561`** (`$283,617`) | **`$847,684`** (**`$5,970/mo`**) |

![V2b Final Blueprint Monte Carlo](artifacts/v2b_final_blueprint_monte_carlo.png)

---

## 1. The 10 Surviving Portfolio Engines (`5,907` Trades)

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
| **9** | **Gold `1H` BB `30/1.75` + `SMA200`** *(MR)* | `XAUUSD` | `1h` 24h **Both-Dirs Snap-Back + Trend**; `3×ATR` SL; `$0.30/oz` | **`1:3.0 R`** | `554` | `31.0%` | **`+92.1 R`** | **`0.15% ($150)`** |
| **10** | **SPX `4H` BB `30/2.50` Both** *(MR)* | `SPX500` | `4h` 24h **Both-Dirs Snap-Back**; `2.5×ATR` SL; `0.60 pt` | **`1:2.0 R`** | `317` | `38.2%` | **`+39.6 R`** | **`0.15% ($150)`** |

![All-Asset Mean Reversion 49-Cell Plateaus](artifacts/all_assets_mr_plateaus.png)
![NQ Mean Reversion 3-Way Plateaus](artifacts/nq_mean_reversion_3way_plateaus.png)

---

## 2. Personal `$100,000` Compounding Performance (`2015–Nov 2026`, `exit_dt`)

| Risk Tier (`Gold Manip / 9 EMAs & MR`) | Ending `$100k` Equity | CAGR | Max DD | Calmar | Daily Sharpe | Daily Sortino |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** (`0.35% / 0.15%`) | **`$1,089,953`** | **`22.30%`** | **`10.81%`** | `2.06` | **`1.99`** | `3.38` |
| **`1.5×` Mild** (`0.525% / 0.225%`) | **`$3,452,960`** | **`34.78%`** | `15.90%` | `2.19` | `1.99` | `3.39` |
| **`2.0×` Little Aggressive** (`0.70% / 0.30%`) | `$10,645,919` | `48.20%` | `20.77%` | `2.32` | `1.99` | `3.40` |
| **`3.0×` Aggressive** (`1.05% / 0.45%`) | `$93,377,586` | `77.96%` | `30.02%` | `2.60` | `1.99` | `3.41` |
| **`4.0×` Super Aggressive** (`1.40% / 0.60%`) | `$737,002,068` | `111.80%` | `38.53%` | `2.90` | `2.00` | `3.43` |

### Personal `$100k` Block-Bootstrap Monte Carlo (`10,000` Paths)

| Tier | Horizon | Median Equity (`P50`) | `P5 → P95` Equity | Median CAGR (`P5 → P95`) | Median Max DD (`P95` Tail) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`1.0×` Base** | `1-Yr` (`12m`) | **`$121,263`** | `$103,270 → $144,044` | **`21.26%`** (`3.3% → 44.0%`) | **`-5.41%`** (`-9.81%`) |
| **`1.0×` Base** | `5-Yr` (`60m`) | **`$264,481`** | `$184,362 → $386,708` | **`21.47%`** (`13.0% → 31.1%`) | **`-8.43%`** (`-13.43%`) |
| **`1.0×` Base** | `11.83-Yr` (`142m`) | **`$1,010,578`** | `$578,945 → $1,789,806` | **`21.59%`** (`16.0% → 27.6%`) | **`-10.12%`** (`-15.22%`) |
| **`1.5×` Mild** | `1-Yr` (`12m`) | **`$133,303`** | `$104,532 → $172,491` | **`33.30%`** (`4.5% → 72.5%`) | **`-8.04%`** (`-14.34%`) |
| **`1.5×` Mild** | `5-Yr` (`60m`) | **`$421,649`** | `$245,096 → $745,493` | **`33.35%`** (`19.6% → 49.4%`) | **`-12.41%`** (`-19.45%`) |
| **`1.5×` Mild** | `11.83-Yr` (`142m`) | **`$3,073,227`** | `$1,312,688 → $7,464,198` | **`33.57%`** (`24.3% → 44.0%`) | **`-14.82%`** (`-22.12%`) |

### Month-Wise Personal `$100k` Growth (`1.0×` Base & `1.5×` Mild Risky)

#### `1.0× Base` (`$100,000 → $1,089,953` | `22.30%` CAGR | `-10.81%` Max DD | `97/143` Positive Months)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Yr Ret** | **End Equity** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | -1.9% | +3.9% | +2.5% | +7.2% | +1.1% | -1.4% | +2.7% | +0.2% | -0.9% | +3.8% | +3.2% | -3.2% | **+18.2%** | `$118,181` |
| **2016** | -4.6% | +5.9% | +2.8% | +2.2% | +0.7% | +3.5% | +0.9% | +0.4% | -3.3% | -1.4% | +3.0% | +4.6% | **+15.1%** | `$136,047` |
| **2017** | +2.5% | -0.9% | +1.8% | +0.1% | -2.4% | +1.2% | +3.3% | +2.1% | +8.1% | +4.2% | +3.1% | -1.3% | **+23.8%** | `$168,369` |
| **2018** | +7.4% | -0.6% | -2.5% | +2.5% | -1.4% | +1.7% | -1.1% | +4.4% | +2.6% | -1.8% | +1.4% | +1.1% | **+14.0%** | `$191,910` |
| **2019** | +3.5% | +1.8% | +4.8% | +5.9% | -3.9% | +3.3% | +1.8% | -0.9% | +3.1% | +0.5% | -1.0% | +2.7% | **+23.3%** | `$236,634` |
| **2020** | +2.6% | +0.6% | -4.8% | +1.0% | +3.4% | +4.0% | +5.2% | +2.4% | -1.8% | -1.4% | +4.2% | +7.9% | **+25.0%** | `$295,896` |
| **2021** | +2.9% | +1.2% | +2.0% | -1.3% | +2.5% | -1.7% | +3.7% | +3.1% | +3.7% | -2.6% | +2.4% | -0.5% | **+16.1%** | `$343,681` |
| **2022** | -0.2% | +3.5% | +5.2% | -4.6% | -0.1% | +2.2% | -2.1% | +1.2% | **-6.2%** | -0.1% | -0.1% | +0.2% | **-1.6%** | `$338,055` |
| **2023** | +5.9% | +0.8% | +2.8% | +0.4% | +3.6% | +3.5% | +2.5% | +1.9% | +1.2% | -2.3% | +8.4% | -2.1% | **+29.5%** | `$437,662` |
| **2024** | +0.3% | -0.1% | +7.5% | +0.2% | +6.8% | +4.6% | **+12.3%** | +4.2% | +1.8% | +0.5% | -1.1% | -2.8% | **+38.6%** | `$606,450` |
| **2025** | +4.7% | -0.4% | -1.3% | +1.5% | +1.6% | +10.2% | -0.5% | +7.9% | +10.3% | +8.4% | +2.8% | -0.5% | **+53.6%** | `$931,541` |
| **2026** | +4.9% | -1.8% | -0.5% | +3.9% | +4.6% | -0.1% | -2.4% | +4.7% | -0.6% | +3.1% | +0.3% | — | **+17.0%** | **`$1,089,953`** |

#### `1.5× Mild Risky` (`$100,000 → $3,452,960` | `34.78%` CAGR | `-15.90%` Max DD | `97/143` Positive Months)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Yr Ret** | **End Equity** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | -2.8% | +5.8% | +3.7% | +10.9% | +1.7% | -2.0% | +4.0% | +0.3% | -1.3% | +5.8% | +4.7% | -4.7% | **+28.1%** | `$128,093` |
| **2016** | -6.9% | +9.0% | +4.2% | +3.3% | +1.0% | +5.3% | +1.3% | +0.6% | -4.9% | -2.1% | +4.5% | +6.9% | **+23.2%** | `$157,777` |
| **2017** | +3.8% | -1.3% | +2.7% | +0.2% | -3.5% | +1.8% | +4.9% | +3.1% | +12.4% | +6.3% | +4.7% | -1.9% | **+37.2%** | `$216,518` |
| **2018** | +11.2% | -0.9% | -3.8% | +3.7% | -2.1% | +2.5% | -1.7% | +6.6% | +3.9% | -2.7% | +2.0% | +1.7% | **+21.3%** | `$262,614` |
| **2019** | +5.3% | +2.7% | +7.3% | +8.9% | -5.8% | +4.9% | +2.7% | -1.4% | +4.7% | +0.7% | -1.5% | +4.0% | **+36.4%** | `$358,178` |
| **2020** | +3.9% | +0.8% | -7.2% | +1.4% | +5.1% | +6.1% | +7.9% | +3.5% | -2.7% | -2.1% | +6.4% | +12.1% | **+39.4%** | `$499,277` |
| **2021** | +4.3% | +1.9% | +3.0% | -1.9% | +3.7% | -2.6% | +5.5% | +4.7% | +5.5% | -3.9% | +3.6% | -0.8% | **+24.8%** | `$622,874` |
| **2022** | -0.4% | +5.3% | +7.9% | -6.8% | -0.2% | +3.3% | -3.2% | +1.8% | **-9.2%** | -0.1% | -0.2% | +0.3% | **-2.7%** | `$605,829` |
| **2023** | +8.9% | +1.2% | +4.2% | +0.5% | +5.4% | +5.2% | +3.8% | +2.8% | +1.8% | -3.5% | +12.8% | -3.1% | **+46.7%** | `$888,622` |
| **2024** | +0.5% | -0.2% | +11.4% | +0.2% | +10.3% | +7.0% | **+18.9%** | +6.3% | +2.7% | +0.7% | -1.7% | -4.2% | **+62.4%** | `$1,443,477` |
| **2025** | +7.1% | -0.6% | -2.0% | +2.2% | +2.4% | +15.6% | -0.7% | +12.0% | +15.7% | +12.8% | +4.3% | -0.7% | **+89.6%** | `$2,736,711` |
| **2026** | +7.5% | -2.7% | -0.7% | +5.9% | +6.9% | -0.2% | -3.6% | +7.1% | -1.0% | +4.6% | +0.5% | — | **+26.2%** | **`$3,452,960`** |

---

## 3. FundedNext Static Prop Performance (`$100k` & `$300k` | `21d` First / `14d` Cycle | Start in `P1` Day 1)

| Version (`P1 / P2 → Funded`) | Funded Risk (`GM / 9 Others`) | Hist Net (`$100k`) | Hist Monthly (`$100k` / **`$300k`**) | Checks (`Avg`) | Resets (`Fd / Ev`) | **5,000-Path MC Mean** (`$300k/mo`) | **MC `P5 → P95`** (`$100k`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1:** `2.5× / 2.0× → 1.00×` *(Safe Base)* | `0.35% / 0.15%` | **`$191,294`** | `$1,343` / **`$4,030`** | `87` (`$2,210`) | **`1 / 0`** | **`$186,662`** (`$3,944/mo`) | `$143,585 → $231,306` | **96.1%** |
| **V2a:** `3.0× / 2.0× → 1.25×` *(Mild+)* | `0.44% / 0.188%` | `$240,213` | `$1,687` / `$5,061` | `103` (`$2,347`) | `2 / 0` | `$235,265` (`$4,970/mo`) | `$182,070 → $291,076` | 94.3% |
| **V2b-Zero:** `2.0× / 2.0× → 1.50×` *(0-Fail)* | `0.525% / 0.225%` | `$278,460` | `$1,956` / `$5,867` | `104` (`$2,706`) | `5 / 0` | `$275,281` (`$5,816/mo`) | `$206,941 → $344,269` | 89.0% |
| **V2b-Safe:** `2.25× / 2.0× → 1.50×` ★ *(FloatSafe)* | `0.525% / 0.225%` | **`$280,882`** | `$1,973` / **`$5,918`** | `104` (`$2,730`) | `5 / 0` | **`$277,884`** (`$5,871/mo`) | `$210,051 → $344,131` | **89.7%** |
| **V2b:** `3.0× / 2.5× → 1.50×` *(Closed Ref)* | `0.525% / 0.225%` | **`$294,525`** | `$2,068` / **`$6,205`** | `113` (`$2,637`) | `5 / 1` | **`$284,375`** (`$6,008/mo`) | `$219,988 → $351,768` | **92.1%** |
| **V2c:** `3.5× / 2.5× → 1.75×` | `0.61% / 0.263%` | `$344,175` | `$2,417` / `$7,251` | `120` (`$2,906`) | `5 / 3` | `$333,571` (`$7,047/mo`) | `$259,439 → $409,086` | 89.7% |
| **V2d:** `3.5× / 2.5× → 2.00×` ★ *(Max 2×)* | `0.70% / 0.30%` | **`$387,512`** | `$2,721` / **`$8,164`** | `127` (`$3,087`) | `6 / 2` | **`$378,929`** (`$8,006/mo`) | `$292,924 → $467,785` | **86.1%** |
| *V2e:* `4.0× / 2.5× → 2.50×` | `0.875% / 0.375%` | `$473,781` | `$3,327` / `$9,982` | `125` (`$3,870`) | `14 / 5` | — | — | — |
| *V2f:* `4.0× / 3.0× → 3.00×` | `1.05% / 0.45%` | `$546,900` | `$3,841` / `$11,523` | `121` (`$4,635`) | `19 / 8` | — | — | — |

### Month-Wise Prop Firm Payouts (`V1 Safe Base 1.00×` & `V2b-FloatSafe 1.50×`)

#### `V1 Safe Base` (`$191,294` Net `$100k` | `$573,882` `$300k` | `87` Checks | `1 Fd / 0 Ev` Blows | `1h` Float: `$132,414`, `0/0` Blows)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **`$100k` Net** | **`$300k` Net** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | *P1* | *P1* | *P2* | *FUND* | `$3,509` | . | `$1,800` | . | . | `$1,878` | `$2,067` | . | **`$9,254`** | `$27,761` |
| **2016** | . | . | . | `$2,049` | `$2,561` | `$2,002` | . | `$3.8k(2)` | . | . | . | . | **`$10,410`** | `$31,230` |
| **2017** | `$1,841` | . | . | . | `$1,811` | . | . | `$1,650` | `$7.0k(3)` | `$1,765` | `$4.7k(2)` | . | **`$18,712`** | `$56,135` |
| **2018** | `$4.1k(2)` | . | . | . | . | . | . | `$2,008` | `$1,659` | . | . | `$1,707` | **`$9,481`** | `$28,444` |
| **2019** | `$2,001` | `$2,039` | `$2,365` | `$4.8k(2)` | `$2,320` | . | . | . | `$1,604` | . | `$2,605` | . | **`$17,779`** | `$53,336` |
| **2020** | . | `$1,724` | . | . | . | `$1,694` | `$3.5k(2)` | `$4.1k(2)` | . | . | . | `$6.2k(2)` | **`$17,206`** | `$51,618` |
| **2021** | `$1,896` | `$1,789` | `$1,654` | . | . | `$2,431` | . | `$1,893` | `$3.6k(2)` | . | . | . | **`$13,246`** | `$39,739` |
| **2022** | . | `$1,653` | `$1,864` | `$1,977` | . | . | . | . | . | *BLN→P1* | *P2* | *P2* | **`$5,495`** | `$16,485` |
| **2023** | *FUND* | . | `$2,549` | . | `$3.9k(2)` | `$2,506` | `$2,048` | `$1,806` | `$2,059` | . | `$2,669` | `$1,654` | **`$19,147`** | `$57,440` |
| **2024** | . | . | `$2,168` | `$1,782` | `$4.4k(2)` | `$4.4k(2)` | **`$9.5k(2)`** | `$1,706` | `$1,991` | `$1,989` | . | . | **`$27,900`** | `$83,700` |
| **2025** | . | . | . | . | . | `$4.2k(2)` | `$5.5k(2)` | `$4.9k(2)` | `$6.4k(2)` | `$6.6k(2)` | `$2,355` | `$2,145` | **`$32,175`** | `$96,526` |
| **2026** | `$1,839` | . | . | `$2,122` | `$3.6k(2)` | . | . | `$1,793` | . | `$2,120` | . | — | **`$11,488`** | `$34,463` |

#### `V2b-FloatSafe ★` (`$280,882` Net `$100k` | `$842,647` `$300k` | `104` Checks | `5 Fd / 0 Ev` Blows | `1h` Float: `$168,792`, `2/0` Blows)
| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **`$100k` Net** | **`$300k` Net** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2015** | *P1* | *P1* | *P2* | *FUND* | `$5,263` | . | `$2,700` | `$1,737` | . | `$2,970` | `$2,180` | . | **`$14,850`** | `$44,551` |
| **2016** | *BLN→P1* | *P2* | *FUND* | `$1,957` | `$3,842` | `$2,294` | `$2,035` | `$2,557` | . | . | *BLN→P2* | *FUND* | **`$12,684`** | `$38,053` |
| **2017** | `$5.1k(2)` | . | . | `$1,798` | . | . | `$1,883` | `$3,212` | `$5.5k(2)` | `$6.7k(2)` | `$6,177` | . | **`$30,342`** | `$91,027` |
| **2018** | `$6.2k(2)` | . | . | . | . | . | . | `$3,013` | `$2,013` | `$3,072` | . | . | **`$14,305`** | `$42,914` |
| **2019** | `$2,968` | `$4.1k(2)` | `$2,489` | `$5.7k(2)` | `$2,958` | . | `$2,584` | . | `$1,602` | `$1,743` | `$2,485` | . | **`$26,634`** | `$79,902` |
| **2020** | `$1,696` | `$2,609` | . | *BLN→P1* | *P2* | `$1,676` | `$5.3k(2)` | `$2,828` | `$1,917` | . | . | `$4.8k(2)` | **`$20,839`** | `$62,516` |
| **2021** | `$7.7k(2)` | `$2,683` | `$2,012` | `$1,972` | . | `$2,142` | `$2,017` | `$1,689` | `$3.6k(2)` | . | . | . | **`$23,855`** | `$71,565` |
| **2022** | . | `$2,364` | `$3.8k(2)` | `$2,966` | . | . | . | . | *BLN→P1* | *P1* | *P1* | *P1* | **`$9,107`** | `$27,321` |
| **2023** | *P1* | *P2* | *P2* | *FUND* | `$1,877` | `$7.0k(2)` | `$1,853` | `$2,659` | `$3.8k(2)` | . | `$4.0k(2)` | . | **`$21,206`** | `$63,619` |
| **2024** | . | . | `$5.7k(2)` | `$5.3k(2)` | `$5.6k(2)` | `$4.9k(2)` | **`$14.2k(2)`** | `$1,874` | `$4.3k(2)` | `$2,326` | . | . | **`$44,314`** | `$132,941` |
| **2025** | *BLN→FUND* | `$1,850` | . | . | . | `$4.7k(2)` | `$8.2k(2)` | `$4.6k(2)` | **`$11.2k(2)`** | `$9.8k(2)` | `$6.8k(2)` | . | **`$47,156`** | `$141,469` |
| **2026** | `$4.4k(2)` | . | . | `$3.5k(2)` | `$2,169` | `$2,516` | . | `$1,814` | . | `$4.2k(2)` | . | — | **`$18,583`** | `$55,750` |

*(Full ledgers including `V2b ClosedRef` `$294,525` and `V2d 2.00×` `$387,512` in [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md).)*

---

## 4. Asymmetric `Phase 1 → Phase 2` Eval Pass Rates (`3,063` Daily Starts) & `10k` Pass-Time MC

| Eval Tier (`P1 → P2`) | Full Pass (`P1+P2`) | `P1` Pass (`+8%`) | `P2` Survival (`Keep P2 \| P1`) | Median / Mean Days | Passed / Mo *(1/day)* | Avg Fee / Funded Acct |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1.0× / 1.0×` Base** | **`96.5%`** (`2,763/2,862`) | `99.7%` | `96.8%` | `245d` (`155d + 56d`) / `259.2d` | **`19.6/mo`** | **`$517`** |
| **`2.0× P1 / 2.0× P2`** *(V2b Zero-Fail)* | **`81.9%`** (`2,432/2,970`) | `87.7%` | `93.4%` | `106d` (`63d + 28d`) / `116.4d` | `17.2/mo` | `$609` |
| **`2.25× P1 / 2.0× P2`** *(FINAL FloatSafe ★)* | **`81.0%`** (`2,413/2,978`) | `85.8%` | **`94.5%`** | **`98d`** (`55d + 28d`) / `107.3d` | **`17.1/mo`** | **`$616`** |
| **`2.5× P1 / 2.0× P2`** *(V1 Max Safety)* | **`77.4%`** (`2,312/2,986`) | `82.8%` | `93.6%` | `88d` (`49d + 26d`) / `98.3d` | `16.4/mo` | `$644` |
| **`3.0× P1 / 2.0× P2`** *(Sweet Spot)* | **`71.5%`** (`2,152/3,010`) | `76.4%` | `93.5%` | `76d` (`39d + 26d`) / `85.8d` | `15.3/mo` | `$698` |
| **`3.0× P1 / 2.5× P2`** *(V2b ClosedRef)* | **`69.1%`** (`2,086/3,018`) | `76.5%` | `90.3%` | `69d` (`39d + 19d`) / `78.1d` | `14.8/mo` | `$722` |
| **`3.5× P1 / 2.5× P2`** *(V2d Eval)* | **`63.7%`** (`1,925/3,020`) | `70.5%` | `90.5%` | `62d` (`31d + 19d`) / `70.3d` | `13.7/mo` | `$783` |
| **`4.0× P1 / 2.5× P2`** *(Fast Sprint)* | **`59.5%`** (`1,797/3,021`) | `65.7%` | `90.5%` | `56d` (`27d + 20d`) / `63.5d` | `12.7/mo` | `$839` |

- **`10,000`-Path MC Eval Pass Times:**
  - **Base (`1.0× / 1.0×`):** `98.3%` first-try pass (`P1 120.3d` Med + `P2 69.6d` Med = **`217.4d` clean / `220.3d` w/ retries**, Mean fees `$508`).
  - **`V2b-FloatSafe` (`2.25× / 2.0×`):** `83.7%` first-try pass (`P1 42.0d` Med + `P2 27.5d` Med = **`82.6d` clean / `94.2d` w/ retries**, Mean fees `$598`).

---

## 5. Forensic Audits, Live Friction & Darwinex Zero Benchmark

Full deep-dive in [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md):
- **Heavy Live Friction & Leave-One-Out (`10-Engine`):** Stressed spreads (`DAX 3.5 pts`, `SPX 1.0 pt`, `JPX 20.0 pts`, `XAU $0.60/oz`, `Core -0.05R`, `EURUSD` heavy friction) keep Personal `$100k` at **`$722,604` (`18.14%` CAGR, `12.99%` DD)**, `V1` Prop at **`$159,624`**, and `V2b` Prop at **`$246,909`**. Dropping any single engine retains `15.59%–21.70%` CAGR and `1.79–1.96` Sharpe.
- **Home-Run Outlier Removal & OOS Splits:** Deleting Top `20` wins retains **`$803,107` (`19.19%` CAGR, `1.79` Sharpe)**; chronological splits accelerate from **`19.81%` IS (`2015–20`)** → **`19.58%` OOS1 (`2021–24`)** → **`36.83%` Forward (`2025–26`, `-4.60%` DD, `2.99` Sharpe)**.
- **Overfitting, Local Jitter, Coin-Flip & Monkey Placebos (`191` Full Portfolios):** Trade `t = 7.34` (`p = 1.21e-13`), Trend vs MR corr **`+0.058`** (`+0.21%/mo` MR cushion in red Trend months). Local Jitter (`40/40 = 100%` green, Med `13.84%` CAGR / `$467.5k` / Prop `$187.6k`) & Same-Structure Random (`49/50 = 98%` green, Med `6.18%` CAGR) crush `50/50` Coin-Flips (`18%` green, `-3.26%` CAGR, `-206 R`) and Blind Monkeys (`28%` green, `-3.07%` CAGR, `-274 R`). (`python scripts/run_10engine_overfitting_monkey_audit.py`)
- **Darwinex Zero Benchmark (`1.0×` & `1.5×`):** `1.0× Base` (`+989.95%`, `-10.81%` DD, `2.75%` 95% Monthly VaR, `-1.82%` worst day) gets **`~2.37×`** DARWIN VaR normalization boost (`1.5× Mildly Risky`: `+3,352.96%`, `-15.90%` DD, `4.11%` VaR, `-2.72%` worst day).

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
python scripts/run_10engine_overfitting_monkey_audit.py # 191-Portfolio Jitter, Coin-Flip & Monkey Audit
```

### Detailed Documentation & MT5 EA
- Forensic Audits, Zero-Tuning Proof & Darwinex Zero: [`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`](docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md)
- Strategy Specs & Blind Plateau Proofs: [`docs/STRATEGY_RULES.md`](docs/STRATEGY_RULES.md)
- Friction, Slippage & Leave-One-Out Audits: [`docs/FRICTION_AND_COMMISSIONS.md`](docs/FRICTION_AND_COMMISSIONS.md)
- FundedNext `21d/14d` Policy, `V1–V2f` & Evals: [`docs/PROP_FIRM_POLICY.md`](docs/PROP_FIRM_POLICY.md)
- Full 143-Month Personal & Prop Ledgers: [`docs/MONTHLY_LEDGER_2015_2026.md`](docs/MONTHLY_LEDGER_2015_2026.md)
- Live MetaTrader 5 EA (`10-Engine`, `0 errors/0 warnings`): [`mt5/ConfigE_10Engine_Master_EA.mq5`](mt5/ConfigE_10Engine_Master_EA.mq5)
