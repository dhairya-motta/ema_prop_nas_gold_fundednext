# Asymmetric Risk Allocation Framework

This document details the mathematical rationale for allocating asymmetric risk across NASDAQ and Gold, and how stepped-risk tiers prevent funded account breaches.

---

## 1. Why Allocate Asymmetric Risk to Gold?

Comparing the statistical trade distribution of the two assets reveals distinct characteristics:

| Asset & Engine | Frequency | Win Rate | Payoff Ratio | Max Annual DD |
| :--- | :---: | :---: | :---: | :---: |
| **NASDAQ 15m Engine** | ~115 trades/yr | 31.6% | 2.97 (with runners) | -12.4 R |
| **Gold Daily Manipulation** | ~18 trades/yr | 44.2% | 2.00 (fixed target) | **-3.8 R** |

### The Mathematical Problem:
If both assets trade with identical risk (e.g. 0.60% per trade):
- Gold generates only ~18 trades per year. A solid $+6\text{ R}$ year on Gold contributes only $6 \times 0.60\% = +3.6\%$ ($\$7,200$) to the account.
- Meanwhile, NASDAQ takes ~115 trades per year and dominates account volatility.

### The Asymmetric Solution:
Because Gold Daily takes few trades with a 44.2% win rate on a 1:2 R:R target, its worst historical drawdown streak in 12 years was only **$-3.8\text{ R}$**. 
- A losing streak on Gold cannot threaten a $10\%$ prop firm drawdown limit.
- Sizing Gold at **1.00% risk** (or 1.50% in evaluations) allows a $+6\text{ R}$ to $+12\text{ R}$ year to generate **+$12,000 to +$24,000** in clean profit buffer per account.
- When NASDAQ enters long chop periods (2015, 2016, 2023, 2024, 2026), Gold offsets the drag and unlocks payouts.

---

## 2. The Stepped Risk Structure (Preserving Capital)

To maintain compliance with the 10% Maximum Loss Limit and 5% Daily Loss Limit, risk automatically scales down based on current account drawdown from peak:

```
Normal Tier (Drawdown < 3.0% / Equity >= $194,000):
  ├── NASDAQ Risk: 0.60% ($1,200)
  └── GOLD Risk:   1.00% ($2,000)
  └── Max Open Combined Risk: 1.60% (Below 3.0% limit)

Mid-Drawdown Tier (3.0% <= Drawdown < 6.0% / Equity $188,000 to $194,000):
  ├── NASDAQ Risk: 0.35% ($700)
  └── GOLD Risk:   0.60% ($1,200)

Deep-Drawdown Tier (Drawdown >= 6.0% / Equity < $188,000):
  ├── NASDAQ Risk: 0.15% ($300)
  └── GOLD Risk:   0.30% ($600)
```

### Why Tier 3 (0.15% / 0.30%) Prevents Blown Accounts:
- At $\$188,000$, the account is $\$8,000$ above the $\$180,000$ kill floor.
- At $0.15\%$ risk ($\$300$ per trade), an account would need to suffer **26 consecutive losses** with zero wins to reach the floor.
- In 15 years of NASDAQ data, the longest losing streak under the 10:00 AM filter was 9 trades.
- This creates an impenetrable barrier that keeps the lowest ever funded equity safely at **$\$185,334.78$** across 12 years.
