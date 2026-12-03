# 7-Engine Config E + JPX 30m + EURUSD 1H: Verified Strategy Execution Rules (`2015 – Nov 2026`)

All **7 portfolio engines** (`4,831` trades across `2015-01-01` to `2026-11-13`) execute strictly on `entry_bar + 1` open (or untouched limit midpoint on Gold Daily Manipulation), deduct native asset friction, cap limit Take-Profits at target `tpp` (no positive gap artifacts), and enforce adverse stop-gap slippage at bar open.

---

## Active Portfolio Engines (`Config E + JPX 30m + EURUSD 1H`)

### 1. Gold Daily Manipulation (`XAUUSD`)
- **Signal:** Daily outside bar (`Low[i] < Low[i-1]` and `High[i] > High[i-1]`) aligned with `EMA(20)` vs `EMA(50)`.
- **Entry & Stop:** Untouched 50% midpoint limit order valid for `72h` checked bar-by-bar on `15m`; SL at bar extreme (min `$0.50/oz`).
- **Target & Risk:** `1:2.0 R` gross (**`1:1.97 R`** net after spread/commission) | Risk: **`0.35%`** (`$350` on `$100k`).
- **2015–2026 Audited:** `234` trades | `44.0%` WR | `+71.9 R`.

### 2. Dhairya `60/180` EMA `10RR` (`NQ`)
- **Setup:** `15m` 24h continuous, **Long-Only** `EMA(60) > EMA(180)` crossover.
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 5.0 pts)` SL | **`1:10.0 R`** TP | **`0.50 pt`** round-turn friction.
- **Risk & Stats:** **`0.15%`** | `684` trades | `13.3%` WR | `+286.2 R`.

### 3. Gold `1H` EMA `5/35` `4RR` (`XAUUSD`)
- **Setup:** `1h` 24h continuous, **Long-Only** `EMA(5) > EMA(35)` crossover (`400`-bar max hold).
- **Stop, Target & Friction:** 5-bar swing low SL (min `$2.00/oz`) | **`1:4.0 R`** TP | **`$0.30/oz`** friction.
- **Risk & Stats:** **`0.15%`** | `620` trades | `24.7%` WR | `+148.9 R`.

### 4. DAX `15m` EMA `25/40` `8RR` (`DE40`)
- **Data Audit Fix:** Rebuilt continuous `2015–2026` UTC M1 feed splicing HistData (`NY → UTC`) with **FXOpen clean UTC DAX (`2020-02..2026-06`)** (`3,401,755` bars, `143/143` months).
- **Setup:** `15m` 24h continuous, **Both Directions (Long + Short)** `EMA(25)` / `EMA(40)` crossover (`10`-day max hold).
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 10.0 pts)` SL | **`1:8.0 R`** capped limit TP | **`2.0 pts`** friction.
- **Risk & Stats:** **`0.15%`** | `1,752` trades | `15.2%` WR | `+459.6 R`.

### 5. SPX `4h` EMA `25/50` `6RR` (`SPX500`)
- **Setup:** `4h` 24h continuous (`spxusd`), **Long-Only** `EMA(25) > EMA(50)` crossover (`15`-day max hold).
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 2.0 pts)` SL | **`1:6.0 R`** capped limit TP | **`0.60 pts`** friction.
- **Risk & Stats:** **`0.15%`** | `142` trades | `38.7%` WR | `+68.8 R`.

### 6. Nikkei 225 `30m` EMA `5/15` `10RR` (`JPXJPY`)
- **Data Verification:** Audited HistData `JPXJPY` `2015–Nov 2026` (`3,525,932` EST→UTC 1m bars, prices `14,845–73,495`, zero symbol corruption).
- **Setup:** `30m` 24h continuous, **Long-Only** `EMA(5) > EMA(15)` crossover — **Pure uncapped TP/SL only (zero `max_hold` / zero time-stops)**.
- **Stop, Target & Friction:** `max(2.0 × Wilder ATR(14), 20.0 pts)` SL | **`1:10.0 R`** capped limit TP | **`10.0 pts`** round-turn friction (`20.0 pts` stressed).
- **Risk & Stats:** **`0.15%`** | `648` trades | `12.7%` WR | **`+187.8 R`**.

### 7. EURUSD `1H` EMA `30/50` `4RR` (`EURUSD`) *(Added Dec 2026)*
- **Setup:** `1h` 24h continuous, **Both Directions (Long + Short)** `EMA(30)` / `EMA(50)` crossover — **Pure uncapped TP/SL only (zero `max_hold`)**.
- **Stop, Target & Realistic Forex Friction:** `max(2.0 × Wilder ATR(14), 3.0 pips)` SL (`0.00030`) | **`1:4.0 R`** capped limit TP | `1.0 pip` spread + `$7/lot` Raw commission (`-26.7 R`) + overnight swaps (`3.5` avg nights, `-0.70p/nt` Long / `-0.10p/nt` Short with `3×` Wednesday rollover, `-29.8 R`).
- **Plateau & OOS Validation:** Broad profitable `40–80 × 25–35 @ 4R` plateau (`PF 1.14` IS, `PF 1.13` Blind OOS1, `PF 1.25` Forward); Gross `+151.0 R (PF 1.26)` → Net **`+94.5 R` (`PF 1.16`)**.
- **Risk & Stats:** **`0.15%`** | `751` trades | `24.1%` WR | **`+94.5 R`**.
