# 6-Engine Config E + JPX 30m: Verified Strategy Execution Rules (`2015 – Nov 2026`)

All **6 portfolio engines** (`4,080` trades across `2015-01-02` to `2026-11-13`) execute strictly on `entry_bar + 1` open (or untouched limit midpoint on Gold Daily Manipulation), deduct native asset friction, cap limit Take-Profits at target `tpp` (no positive gap artifacts), and enforce adverse stop-gap slippage at bar open.

---

## Active Portfolio Engines (`Config E + JPX 30m`)

### 1. Gold Daily Manipulation (`XAUUSD`)
- **Signal:** Daily outside bar (`Low[i] < Low[i-1]` and `High[i] > High[i-1]`) aligned with `EMA(20)` vs `EMA(50)`.
- **Entry & Stop:** Untouched 50% midpoint limit order valid for `72h` checked bar-by-bar on `15m`; SL at bar extreme (min `$0.50/oz`).
- **Target & Risk:** `1:2.0 R` gross (**`1:1.97 R`** net after spread/commission) | Risk: **`0.35%`** (`$350` on `$100k`).
- **2015–2026 Audited:** `234` trades | `44.0%` WR | `+71.9 R` | PF **`1.55`** | Sharpe `0.93`.

### 2. Dhairya `60/180` EMA `10RR` (`NQ`)
- **Setup:** `15m` 24h continuous, **Long-Only** `EMA(60) > EMA(180)` crossover.
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 5.0 pts)` SL | **`1:10.0 R`** TP | **`0.50 pt`** round-turn friction.
- **Risk & Stats:** **`0.15%`** | `684` trades | `13.3%` WR | `+286.2 R` | PF **`1.46`** | Sharpe `0.84`.

### 3. Gold `1H` EMA `5/35` `4RR` (`XAUUSD`)
- **Setup:** `1h` 24h continuous, **Long-Only** `EMA(5) > EMA(35)` crossover (`400`-bar max hold).
- **Stop, Target & Friction:** 5-bar swing low SL (min `$2.00/oz`) | **`1:4.0 R`** TP | **`$0.30/oz`** friction.
- **Risk & Stats:** **`0.15%`** | `620` trades | `24.7%` WR | `+148.9 R` | PF **`1.33`** | Sharpe `0.81`.

### 4. DAX `15m` EMA `25/40` `8RR` (`DE40`)
- **Data Audit Fix:** Rebuilt continuous `2015–2026` UTC M1 feed splicing HistData (`NY → UTC`) with **FXOpen clean UTC DAX (`2020-02..2026-06`)** (`3,401,755` bars, `143/143` months).
- **Setup:** `15m` 24h continuous, **Both Directions (Long + Short)** `EMA(25)` / `EMA(40)` crossover (`10`-day max hold).
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 10.0 pts)` SL | **`1:8.0 R`** capped limit TP | **`2.0 pts`** friction.
- **Risk & Stats:** **`0.15%`** | `1,752` trades | `15.2%` WR | `+459.6 R` | PF **`1.29`** | Sharpe **`1.00`**.

### 5. SPX `4h` EMA `25/50` `6RR` (`SPX500`)
- **Setup:** `4h` 24h continuous (`spxusd`), **Long-Only** `EMA(25) > EMA(50)` crossover (`15`-day max hold).
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 2.0 pts)` SL | **`1:6.0 R`** capped limit TP | **`0.60 pts`** friction.
- **Risk & Stats:** **`0.15%`** | `142` trades | `38.7%` WR | `+68.8 R` | PF **`1.78`** | Sharpe `0.78`.

### 6. Nikkei 225 `30m` EMA `5/15` `10RR` (`JPXJPY`) *(Added Dec 2026)*
- **Data Verification:** Audited HistData `JPXJPY` `2015–Nov 2026` (`3,525,932` EST→UTC 1m bars, prices `14,845–73,495`, zero symbol corruption).
- **Setup:** `30m` 24h continuous, **Long-Only** `EMA(5) > EMA(15)` crossover — **Pure uncapped TP/SL only (zero `max_hold` / zero time-stops)**.
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 20.0 pts)` SL | **`1:10.0 R`** capped limit TP | **`10.0 pts`** round-turn friction (`20.0 pts` stressed).
- **Plateau Validation:** `100%` of `3×3` neighbors profitable across Full, IS (`1.28 PF`), Blind OOS1 (`1.23 PF`), and Forward (`1.53 PF`); all `17/17` cells in `Fast 5–20 × Slow 15–35 @ 10R` remain profitable across all three windows. Retains `PF 1.21` (`+136.9 R`) at double `20.0 pt` friction.
- **Risk & Stats:** **`0.15%`** | `648` trades | `12.7%` WR | **`+187.8 R`** | PF **`1.30`** | Sharpe `0.58`.
