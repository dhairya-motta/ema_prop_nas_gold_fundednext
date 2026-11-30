# Multi-Asset Prop Trading System: NASDAQ 15m + Gold Daily (FundedNext Pro)

An institutional-grade multi-asset quantitative trading system designed for proprietary firm funded accounts. Combines a 15-minute intraday trend-following engine on **NASDAQ (US100)** with a daily outside-bar manipulation engine on **Gold (XAU/USD)** under an asymmetric stepped-risk allocation framework. 

Fully audited against **FundedNext Stellar 2-Step** rules and the **FundedNext Pro Scale-Up Program** across 12 years of tick-resampled execution data (2015–2026).

---

## 📊 Executive Performance Summary (2015–2026: 12 Years)

*Simulated across 3x $200k FundedNext Stellar Accounts ($600,000 Starting Capital) under FundedNext Pro Scale-Up:*

| Metric | Unscaled Baseline ($200k Fixed) | FundedNext Pro Scaled (+25% Boost) |
| :--- | :---: | :---: |
| **Net Cash Pocketed in Bank** | **$604,733.63** | **$804,007.02** |
| **Gross Bank Payouts** | $611,333.57 | **$810,606.96** |
| **Average Monthly Net Income** | $4,288.89 / mo | **$5,702.18 / mo** |
| **Blown Funded Accounts** | **0 (Zero)** | **0 (Zero)** |
| **Lowest Ever Account Equity** | $185,334.78 (Buffer: +$5,334) | $185,334.78 |
| **Total Active Managed Capital** | $600,000.00 | **$937,500.00** |
| **Profit Split** | 80% | **90%** (Permanently after Scale 1) |

---

## 🎲 Rolling Daily Evaluations & 10,000-Path Monte Carlo Audit

We conducted a dual-layer statistical validation:
1. **Daily Rolling Evaluation Audit**: 3,006 challenges simulated assuming **1 new evaluation was purchased every single business day** from 2015 to 2026.
2. **10,000-Path Bootstrap Monte Carlo**: Full trade sequence randomization testing worst-case clustering risk.

| Metric | Daily Rolling Historical (3,006 Evals) | Monte Carlo Bootstrap (10,000 Sims) |
| :--- | :---: | :---: |
| **Phase 1 Pass Rate** | **82.97%** (2,494 / 3,006) | **78.39%** |
| **Full Funded Pass Rate** | **69.33%** (2,084 / 3,006) | **63.64%** |
| **Average Time to Pass (Calendar)** | **145.7 days** (~4.8 months) | N/A (resampled trades) |
| **Median Time to Pass (Calendar)** | **131.0 days** (~4.3 months) | N/A (resampled trades) |
| **Fastest 10% (10th Percentile)** | **48.0 days** (~1.6 months) | **14.0 trades** |
| **Median Trades to Funded** | **47.0 trades** | **40.0 trades** |
| **Funded 1-Year Survival Rate** | **100.00%** (0 blown) | **99.78%** (0.22% ruin rate) |

![Monte Carlo & Rolling Eval Audit](artifacts/portfolio_monte_carlo_and_rolling_evals.png)

---

## 📈 Visual Ledger & Equity Curves

### 1. FundedNext Pro Capital Scaling Trajectory
![FundedNext Pro Scaling Ledger](artifacts/fundednext_pro_scaling_financial_ledger.png)

### 2. Multi-Asset Portfolio Synergy vs. Single-Asset Drawdowns
![Portfolio Synergy Ledger](artifacts/portfolio_nasdaq_gold_asymmetric_ledger.png)

---

## ⚙️ The Two Complementary Trading Engines

```
┌──────────────────────────────────────────────┐    ┌──────────────────────────────────────────────┐
│          NASDAQ (US100) 15m Engine           │    │          Gold (XAU/USD) Daily Engine         │
├──────────────────────────────────────────────┤    ├──────────────────────────────────────────────┤
│ • Timeframe: 15-Minute (RTH)                 │    │ • Timeframe: Daily (24h / Close 5 PM ET)     │
│ • Signal: 20/40 EMA Crossover                │    │ • Pattern: Outside Bar Liquidity Sweep       │
│ • Filter: Strictly >= 10:00 AM ET (No Open)  │    │ • Filter: EMA 20 > EMA 50 Trend Alignment    │
│ • Stop Loss: 2.0x ATR(14)                    │    │ • Entry: 50% Limit Retracement Order         │
│ • Exit: Trailing EMA 26 Runner               │    │ • Stop Loss: Extreme Candle Wick             │
│ • Frequency: ~115 trades/yr                  │    │ • Target: Fixed 1:2.0 R:R Ratio              │
│ • Win Rate: 31.6% | Payoff: 2.97             │    │ • Frequency: ~18 trades/yr                   │
│ • Historical Total: +255.36 R                │    │ • Win Rate: 44.2% | Max Annual DD: -3.8 R    │
│                                              │    │ • Historical Total: +62.30 R                 │
└──────────────────────────────────────────────┘    └──────────────────────────────────────────────┘
```

---

## 🛡️ Asymmetric Stepped-Risk Architecture

Because Gold Daily takes only ~18 trades per year with a 44.2% win rate and a maximum historical drawdown of only $-3.8\text{ R}$, **Gold is allocated an asymmetric risk boost** to generate meaningful account growth without endangering the account:

```
Normal Tier (Drawdown < 3.0% / Equity >= $194k):
  ├── NASDAQ Risk: 0.60% ($1,200)
  └── GOLD Risk:   1.00% ($2,000)
  └── Combined Open Risk: 1.60% (Strictly below FundedNext 3.0% ceiling)

Mid-Drawdown Tier (3.0% <= Drawdown < 6.0% / Equity $188k - $194k):
  ├── NASDAQ Risk: 0.35% ($700)
  └── GOLD Risk:   0.60% ($1,200)

Deep-Drawdown Tier (Drawdown >= 6.0% / Equity < $188k):
  ├── NASDAQ Risk: 0.15% ($300)  <-- Requires 26 consecutive losses to blow account
  └── GOLD Risk:   0.30% ($600)
```

---

## 🏛️ FundedNext Pro Scale-Up Mechanics (Verified with Support)

1. **Cycle Timings**: 
   - Cycle 1: 21 calendar days from account start.
   - Cycle 2+: 14 calendar days minimum between reward requests.
   - *Strategic Rule*: You can hold past Day 14 and only request payouts when cycle profit reaches $\ge 4\%$, ensuring every payout counts as a qualifying cycle!
2. **The 4-Cycle Rule**: 4 qualifying reward cycles (each gaining $\ge 4\%$ account growth). Progress is non-consecutive and never resets on chop cycles.
3. **Maturity Milestone**: Account must be active for a minimum of 2 months (60 days) before scaling.
4. **Scale-Up Rewards**:
   - **+25% Balance Boost**: $\$200\text{k} \rightarrow \$250\text{k} \rightarrow \$312.5\text{k}$ up to $\$4\text{M}$.
   - **90% Profit Split** (permanent).
   - **+$3,900 Challenge Bonus** disbursed per account upon Scale 1.
   - **10% Static Floor Recalculation**: Anchors to $90\%$ of the new scaled base.

---

## 📅 12-Year Audited Financial Ledger (3x Stellar Accounts)

```
========================================================================================================
12-YEAR FINANCIAL LEDGER: 3x STELLAR ACCOUNTS (FUNDEDNEXT PRO SCALE-UP PROGRAM)
========================================================================================================
 Year      Gross Payouts      Rebuys/Spent         Net Cash   Funded Capital   Payout Mos    Zero Mos
--------------------------------------------------------------------------------------------------------
 2015        $42,458.56         $6,599.94      +$35,858.62         $600,000        2 mos        9 mos
 2016        $42,339.20             $0.00      +$42,339.20         $600,000        2 mos       10 mos
 2017        $18,368.33             $0.00      +$18,368.33         $600,000        1 mos       11 mos
 2018        $46,728.57             $0.00      +$46,728.57         $600,000        2 mos       10 mos
 2019       $186,209.22             $0.00     +$186,209.22         $750,000 🚀     6 mos        6 mos
 2020       $121,756.39             $0.00     +$121,756.39         $750,000        4 mos        8 mos
 2021       $228,703.79             $0.00     +$228,703.79         $937,500 🚀     3 mos        9 mos
 2022             $0.00             $0.00            $0.00         $937,500        0 mos       12 mos
 2023             $0.00             $0.00            $0.00         $937,500        0 mos       12 mos
 2024        $30,732.95             $0.00      +$30,732.95         $937,500        1 mos       11 mos
 2025             $0.00             $0.00            $0.00         $937,500        0 mos       12 mos
 2026        $93,309.96             $0.00      +$93,309.96         $937,500        3 mos        7 mos
--------------------------------------------------------------------------------------------------------
TOTAL       $810,606.96         $6,599.94     +$804,007.02         $937,500       24 mos      118 mos
```

---

## 🚀 Quickstart & Reproduction

### Installation
```bash
git clone https://github.com/dhairya-motta/ema_prop_nas_gold_fundednext.git
cd ema_prop_nas_gold_fundednext
pip install -r requirements.txt
```

### Run Full 12-Year Backtest
```bash
python scripts/run_full_backtest.py
```

### TradingView Pine Script (v5)
Load the automated indicators directly into TradingView:
- [pinescript/nasdaq_15m_ema26_runner.pine](pinescript/nasdaq_15m_ema26_runner.pine)
- [pinescript/gold_daily_manipulation.pine](pinescript/gold_daily_manipulation.pine)

---

## 📚 Detailed Documentation

- [System Trading Rules](docs/SYSTEM_RULES.md)
- [FundedNext Pro Policy & Support Verification](docs/FUNDEDNEXT_PRO_POLICY.md)
- [Asymmetric Risk Allocation Framework](docs/ASYMMETRIC_RISK_FRAMEWORK.md)

---

## ⚖️ License
MIT License. Developed for quantitative proprietary trading research.
