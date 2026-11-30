# Multi-Asset Prop Trading System Rules

This document outlines the exact quantitative execution rules for the two complementary trading engines powering the portfolio.

---

## Engine 1: NASDAQ 15m Trend Engine (Tech Index)

### 1. Indicators & Timeframe
- **Timeframe**: 15-Minute (`15m`)
- **Fast EMA**: 20-period Exponential Moving Average
- **Slow EMA**: 40-period Exponential Moving Average
- **Runner Trailing EMA**: 26-period Exponential Moving Average
- **Volatility Filter**: 14-period Average True Range (ATR)

### 2. Time Window & Entry Filter
- **Opening Bell Delay**: Signals occurring prior to **10:00 AM Eastern Time (ET)** are strictly ignored.
- **Entry Window**: 10:00 AM ET to 4:00 PM ET.
- *Rationale*: Eliminates opening bell chop, false breakouts, and high-spread volatility spikes between 09:30 and 10:00 AM ET.

### 3. Entry Rules
- **Long Signal**: 20 EMA crosses above 40 EMA during the entry window.
- **Short Signal**: 20 EMA crosses below 40 EMA during the entry window.
- **Execution Price**: Bar close at signal confirmation.

### 4. Stop Loss & Risk Sizing
- **Stop Loss Distance**: $2.0 \times \text{ATR}(14)$ from entry price, bounded between $10.0$ and $200.0$ points.
- **Long Stop Loss**: $\text{Entry Price} - \text{Risk Distance}$
- **Short Stop Loss**: $\text{Entry Price} + \text{Risk Distance}$

### 5. Exit Mechanics
Trades exit upon the **first** of the following conditions:
1. **Hard Stop Loss**: Price touches the initial stop loss.
2. **Trailing Runner Exit**:
   - For Longs: Bar closes below the **EMA 26** line.
   - For Shorts: Bar closes above the **EMA 26** line.
3. **Opposite Crossover**: 20 EMA crosses 40 EMA in the opposite direction.

---

## Engine 2: Gold (XAU/USD) Daily Manipulation Engine (Commodity)

### 1. Indicators & Timeframe
- **Timeframe**: Daily (`24h` / 1-Day)
- **Trend Filters**: 20-period EMA & 50-period EMA
- **Pattern**: Outside Bar Liquidity Sweep (Manipulation Candle)

### 2. Pattern Identification (At Daily Close 5:00 PM ET)
A manipulation candle occurs when bar $i$ fulfills:
$$\text{Low}[i] < \text{Low}[i-1] \quad \text{AND} \quad \text{High}[i] > \text{High}[i-1]$$
- **Bullish Manipulation Setup**: Outside bar closes **Green** ($\text{Close} > \text{Open}$) AND $\text{EMA 20} > \text{EMA 50}$.
- **Bearish Manipulation Setup**: Outside bar closes **Red** ($\text{Close} < \text{Open}$) AND $\text{EMA 20} < \text{EMA 50}$.

### 3. Entry & Stop Loss (Solving the "SL Too Big" Problem)
Entering at market close on a daily outside bar incurs an excessively large stop loss. To solve this:
- **Order Type**: Pending **Limit Order at the 50% Midpoint** of the manipulation candle:
  $$\text{Entry Price} = \frac{\text{High} + \text{Low}}{2.0}$$
- **Stop Loss**: Placed at the extreme wick of the manipulation bar:
  - Long SL: Manipulation Bar Low
  - Short SL: Manipulation Bar High
- **Risk Distance**: Exactly $50\%$ of the manipulation bar range (halves the stop loss distance and doubles effective R:R).
- **Order Validity**: Limit order remains active for up to **3 trading days**. If unfilled, it is cancelled.

### 4. Take Profit Target
- Fixed **1:2.0 Risk-to-Reward Ratio**:
  - Long Target: $\text{Entry Price} + 2.0 \times \text{Risk Distance}$
  - Short Target: $\text{Entry Price} - 2.0 \times \text{Risk Distance}$
