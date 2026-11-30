# Institutional Friction, Spread & Slippage Sensitivity Audit

Every backtest in this repository includes explicit modeling of broker friction.

---

## 1. Baseline Modeling
- **Gold Manipulation:** Target reduced from 2.00 R to **1.97 R** to account for 20¢ spread + commission.
- **Dhairya 60/180 EMA:** Hard **0.50 NQ point ($10/contract)** penalty + adverse opening gap check.
- **Fibo London:** Maker-limit orders at 33.0% retracement.
- **Silver Bullet:** **0.75 NQ point ($15/contract)** round-turn commission & spread penalty.

---

## 2. Sensitivity Matrix Across 7,189 Trades

| Friction Scenario | Dollar Cost / Trade | Personal $100k Final | 10-Yr CAGR | Max Drawdown | Prop Firm Cash Wired ($100k) | Payout Checks | Survival Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (As Backtested)** | Native engine models | **$470,080** | **16.74%** | **9.29%** | **$128,850** | **57** | **Zero Blowouts** |
| **Realistic Prop Firm** | **$5.00 / trade** (0.02 R) | **$336,082** | **12.89%** | **10.85%** | **$100,791** | **45** | **Zero Blowouts** |
| **Conservative CFD Broker** | **$10.00 / trade** (0.04 R) | **$240,277** | **9.16%** | **14.89%** | **$74,553** | **32** | **Zero Blowouts** |
| **Heavy Slippage Stress** | **$15.00 / trade** (0.06 R) | **$171,780** | **5.56%** | **18.75%** | **$47,466** | **21** | **Zero Blowouts** |
| **Extreme Black Swan Tax**| **$20.00 / trade** (0.08 R) | **$122,808** | **2.08%** | **22.44%** | **$30,372** | **14** | **Zero Blowouts** |

Even under an extreme stress test of stripping **$20.00 per trade** across 7,189 trades, the portfolio **never blew up** and extracted **+$30,372 in bank payouts**.
