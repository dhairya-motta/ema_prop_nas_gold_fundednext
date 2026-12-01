# Master Trio Core: Verified Strategy Execution Rules (2015 – Oct 2026)

Following a full zero-lookahead, unified-data, and native-friction audit across `2015-01-01` to `2026-10-02`, **3 core engines** passed every statistical and execution check (`1,538` trades total), while high-frequency NQ session engines were audited and discarded (documented below).

---

## Active Core Engines

### 1. Engine 1: Gold Daily Manipulation Strategy
- **Instrument:** XAUUSD (Spot Gold / Futures)
- **Window / Horizon:** Signals on Daily candles; limit order valid for **72 hours** checked bar-by-bar on 15m data.
- **Signal:** Daily outside bar (`Low[i] < Low[i-1]` AND `High[i] > High[i-1]`).
- **Trend Filter:** Green daily candle AND `Daily EMA(20) > EMA(50)` for Longs; Red daily candle AND `Daily EMA(20) < EMA(50)` for Shorts.
- **Entry & Stop:** Limit order at **50% midpoint** `(High + Low) / 2`. Stop at bar extreme (`Low` for Long, `High` for Short; min risk `$0.50/oz`).
- **Target & Friction:** Fixed `1:2.0 R`, credited as **`1:1.97 R`** net after spread/commission.
- **Risk Allocation:** **`0.35%`** (`$350` on `$100k` account).
- **2015–2026 Audited:** `234` trades | `44.0%` WR | `+71.9 R` | PF **`1.55`** | `t = +3.18`.

### 2. Engine 2: Dhairya 60/180 EMA 10RR Trend Engine
- **Instrument:** NQ (Nasdaq 100 Futures / CFDs)
- **Timeframe:** 15-minute **24h continuous** bars (`nq_20y.csv` + `nq_2026.csv`).
- **Setup:** **Long-Only** crossover of `15m EMA(60)` crossing above `15m EMA(180)`.
- **Execution:** Next-bar open (`i+1`), single active position at a time.
- **Stop Loss:** `max(2.0 × 14-period Wilder ATR, 5.0 pts)`.
- **Target & Friction:** Strict **`1:10.0 R`** target, deducting **`0.50` NQ points** (`$10`/contract) round-turn friction + opening gap check.
- **Risk Allocation:** **`0.15%`** (`$150` on `$100k` account).
- **2015–2026 Audited:** `684` trades | `13.3%` WR (breakeven `9.1%`) | `+286.2 R` | PF **`1.46`** | `t = +2.90`.

### 3. Engine 3: Gold 1H EMA 5/35 Trend Engine (4.0 RR)
- **Instrument:** XAUUSD (Spot Gold / Futures)
- **Timeframe:** 1-Hour **24h continuous** bars.
- **Setup:** **Long-Only** crossover of `1h EMA(5)` crossing above `1h EMA(35)`.
- **Execution:** Next-bar open (`i+1`), maximum hold `400` bars, no overlapping positions.
- **Stop Loss:** **5-bar swing low** (`min(low[i-5:i+1])`), floored at **min `$2.00/oz`**.
- **Target & Friction:** Strict **`1:4.0 R`** target, deducting **`$0.30/oz`** (`$30`/lot) friction + opening gap check.
- **Risk Allocation:** **`0.15%`** (`$150` on `$100k` account).
- **2015–2026 Audited:** `620` trades | `24.7%` WR (breakeven `20.0%`) | `+148.9 R` | PF **`1.33`** | `t = +2.79`.

---

## Discarded Engines (Audit Results)
- **Fibo 50-pt NY Open (`09:30 EST`):** `-123.4 R` (`21.5%` WR) — opening whipsaw.
- **Fibo London Variant B (`02:30–05:00 EST`):** `+106.0 R` gross at zero friction (`2015–24`), **`-458.9 R` (`PF 0.86`, `t = -4.75`)** across `4,585` trades (`2015–26`) once `0.50 pt` spread/commission is applied. Gross edge is smaller than execution friction.
- **Silver Bullet AM+PM (`10:00` & `14:00 EST`):** Prior `+143.9 R` relied on a same-bar intra-candle lookahead bug (`98` instant `100% WR` hits). With `entry_bar + 1` execution and `0.75 pt` friction applied across `3,278` trades (`2015–26`): **`-278.3 R` (`PF 0.84`, `t = -4.87`)** (`-325.2 R` in Limit-Order mode).
