# Master Quint Symphony: Strategy Execution Rules

The portfolio executes **5 non-overlapping, market-session-distinct engines** across **Gold (XAUUSD)** and **Nasdaq 100 (NQ)** (`8,040` audited trades, 2015–2026).

---

## 1. Engine 1: Gold Daily Manipulation Strategy
- **Instrument:** XAUUSD (Spot Gold / Futures)
- **Window / Horizon:** Signals evaluated on Daily candles; 50% limit order active for 72 hours (tracked bar-by-bar on 15m data).
- **Signal:** Daily **outside manipulation candle** (`Low[i] < Low[i-1]` AND `High[i] > High[i-1]`).
- **Trend Filter:** Daily `Close > Open` AND `Daily 20 EMA > 50 EMA` for Longs; `Close < Open` AND `Daily 20 EMA < 50 EMA` for Shorts.
- **Execution:** Limit order placed at the exact **50% midpoint** `(High + Low) / 2` of the outside bar.
- **Stop Loss:** Manipulation candle extreme (`Low` for Long, `High` for Short; minimum risk `$0.50/oz`).
- **Target R:R:** **`1:1.97 R`** net (`1:2.0 R` minus spread & commission).
- **Risk per Trade:** **`0.40%`** (`$400` on `$100k` account).

---

## 2. Engine 2: Dhairya 60/180 EMA 10RR Trend Engine
- **Instrument:** NQ (Nasdaq 100 Futures / CFDs)
- **Timeframe:** 15-minute 24h continuous bars (best trend continuations cluster during NY cash hours `11:00–15:30 EST`).
- **Setup:** **Long-Only** crossover of `15m EMA(60)` crossing above `15m EMA(180)`.
- **Execution:** Market entry on the open of the next bar (`i+1`), single active position at a time.
- **Stop Loss:** `max(2.0 × 14-period Wilder ATR, 5.0 pts)`.
- **Target R:R:** Strict **`1:10.0 R`** target, deducting **`0.50` NQ points** (`$10`/contract) round-turn friction + adverse opening gap check.
- **Win Rate:** `15.6%` across 2015–2024 (breakeven required: `9.1%`).
- **Risk per Trade:** **`0.20%`** (`$200` on `$100k` account).

---

## 3. Engine 3: Fibo London Variant B Strategy
- **Instrument:** NQ (Nasdaq 100) / DAX
- **Anchor Range:** Pre-London impulse range measured **`01:10 – 02:22 EST`**.
- **Breakout Bias:** Break below range low triggers `LONG` bias (`fib_1 = range_high`, `fib_0 = trailing extreme low`); break above range high triggers `SHORT` bias. Invalidated if price touches `fib_1`.
- **Entry Window:** **`02:30 – 05:00 EST`**. Market entry when 1m close retraces into **`23.6%–40.0%` Fibonacci** pocket, or resting Limit order at **`33.0%` Fib**.
- **Stop Loss:** Hard stop placed at `0%` Fib extreme (`fib_0`).
- **Target R:R:** **`1:2.0 R`**.
- **Session Cap:** Maximum **2 stop losses** per session (or stops after 1 win); closes Friday `15:50 EST`.
- **Risk per Trade:** **`0.25%`** (`$250` on `$100k` account).

> **Note on Discarded Variant:** **Fibo 50-pt NY Open (`09:30 AM EST`)** was audited over the same period, suffered severe opening whipsaw (`-123.4 R` net loss, `21.5%` WR), and was **permanently discarded**.

---

## 4. Engine 4: Silver Bullet AM & PM with ATR Filter
- **Instrument:** NQ (Nasdaq 100)
- **Volatility Filter:** Trade only when **`14-period Daily ATR > 100 pts`** (filters low-volatility chop).
- **Session Windows:**
  - **AM Session:** Liquidity range `09:30 – 09:59 EST` → Execution window **`10:00 – 11:00 EST`**.
  - **PM Session:** Liquidity range `13:30 – 13:59 EST` → Execution window **`14:00 – 15:00 EST`**.
- **Setup:** Liquidity sweep of session high/low followed by a 1m candle close back inside the range (mean-reversion / failed breakout).
- **Stop Loss:** `1.0 pt` beyond the sweep extreme (`sweep_extreme ± 1.0`).
- **Target R:R:** Strict **`1:1.0 R`**.
- **Win Rate:** `52.8%` steady cash-flow anchor.
- **Risk per Trade:** **`0.20%`** (`$200` on `$100k` account).

---

## 5. Engine 5: Gold 1H EMA 5/35 Trend Engine (4.0 RR)
- **Instrument:** XAUUSD (Spot Gold / Futures)
- **Timeframe:** 1-Hour 24h continuous bars (`627` trades across 2015–2026).
- **Setup:** **Long-Only** crossover of `1h EMA(5)` crossing above `1h EMA(35)`.
- **Execution:** Market entry on the open of bar `i+1`; maximum hold `400` bars; no overlapping positions.
- **Stop Loss:** **5-bar swing low** (`min(low[i-5:i+1])`), floored at **minimum `$2.00/oz`** risk distance.
- **Target R:R:** Strict **`1:4.0 R`** target, deducting **`$0.30/oz`** friction (`$30`/lot, 50% buffer over institutional raw spreads) + adverse gap check.
- **Win Rate:** `24.4%` across 2015–2026 (breakeven required: `20.0%`; Profit Factor `1.31`; Trade Sharpe `0.76`).
- **Risk per Trade:** **`0.15%`** (`$150` on `$100k` account).
