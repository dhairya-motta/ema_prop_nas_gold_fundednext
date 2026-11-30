# Master Quad Symphony: Strategy Execution Rules

The portfolio executes 4 non-overlapping, market-session-distinct engines across **Gold (XAUUSD)** and **Nasdaq 100 (NQ)**.

---

## 1. Engine 1: Gold Daily Manipulation Strategy
- **Instrument:** XAUUSD (Spot Gold)
- **Time Window:** 08:00 AM – 09:30 AM EST (NY Pre-Market Liquidity Crossover)
- **Execution:** Limit order placed at the exact 50% midpoint of previous day outside manipulation bars.
- **Trend Filter:** Daily 20 EMA > Daily 50 EMA for Longs; Daily 20 EMA < Daily 50 EMA for Shorts.
- **Risk per Trade:** 0.40% ($400 on $100k account).
- **Target R:R:** 1:1.97 R (deducting raw spread & commission).
- **Daily Cap:** Maximum 1 trade per day.

---

## 2. Engine 2: Dhairya 60/180 EMA 10RR Trend Engine
- **Instrument:** NQ (Nasdaq 100 Futures / CFDs)
- **Time Window:** 11:00 AM – 15:30 PM EST (Cash Session Trend Continuations)
- **Setup:** 15-minute 60 EMA crossing over 180 EMA.
- **Execution:** Market execution on opening of the confirmation candle.
- **Risk per Trade:** 0.20% ($200 on $100k account).
- **Stop Loss:** 2.0x 14-period ATR.
- **Target R:R:** Strict 1:10.0 R (Risk $200 to make $2,000).
- **Win Rate:** 15.6% (Breakeven required: 9.1%).
- **Daily Cap:** Maximum 1 trade per day.

---

## 3. Engine 3: Fibo London Variant B Strategy
- **Instrument:** NQ (Nasdaq 100) / DAX
- **Time Window:** 02:30 AM – 05:00 AM EST (London Pre-Market / Open)
- **Setup:** Measures pre-market impulse range (01:10 – 02:22 EST).
- **Execution:** Market entry when price retraces into the 23.6%–40.0% Fibonacci pocket (or Limit order at 33.0%).
- **Risk per Trade:** 0.25% ($250 on $100k account).
- **Stop Loss:** Hard stop placed at 0% Fib extreme of the impulse wave.
- **Target R:R:** 1:2.0 R.
- **Daily Cap:** Maximum 2 stop losses per session.

---

## 4. Engine 4: Silver Bullet AM & PM with ATR Filter
- **Instrument:** NQ (Nasdaq 100)
- **Time Windows:** 
  - AM Session: 10:00 AM – 11:00 AM EST (Liquidity range: 09:30 – 09:59 EST)
  - PM Session: 14:00 PM – 15:00 PM EST (Liquidity range: 13:30 – 13:59 EST)
- **Filter:** 14-period Daily ATR > 100 (avoids choppy consolidation).
- **Setup:** Sweep of session high/low liquidity with candle close back inside range.
- **Risk per Trade:** 0.20% ($200 on $100k account).
- **Target R:R:** Strict 1:1.0 R with 0.75 pt commission/slippage penalty applied.
- **Daily Cap:** Maximum 2 stop losses per session.
- **Win Rate:** 52.8% steady cash flow.
