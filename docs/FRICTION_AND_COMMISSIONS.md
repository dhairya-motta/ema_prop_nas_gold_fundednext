# Institutional Friction, Spread & Slippage Sensitivity Audit

Every backtest and portfolio ledger in this repository incorporates execution friction modeling across all **8,040 trades (2015–2026)**.

---

## 1. Baseline Engine-Level Friction Modeling
- **Engine 1 — Gold Manipulation:** Take-profit reduced from `2.00 R` to **`1.97 R`** net to account for spread + commission.
- **Engine 2 — Dhairya 60/180 EMA (NQ):** Hard **`0.50` NQ point (`$10`/contract)** round-turn penalty + adverse opening gap slippage check.
- **Engine 3 — Fibo London (NQ):** Resting maker-limit entries at `33.0%` Fib or confirmation closes; audited with portfolio-level extra friction sensitivity below.
- **Engine 4 — Silver Bullet (NQ):** Stress-tested against `0.75` NQ point (`$15`/contract) institutional spread/commission penalties (`scripts/run_friction_stress_test.py`).
- **Engine 5 — Gold 1H EMA 5/35 (XAUUSD):** Hard **`$0.30/oz` (`$30`/lot)** round-turn friction deducted on every trade (a 50% safety buffer over typical `0.15–0.20/oz` raw institutional spreads) + opening gap check.

---

## 2. Portfolio-Wide Extra Friction Sensitivity Matrix (`8,040` Trades, 2015–2026)

On top of the native engine deductions above, we subtracted an *additional* `0.00 R` to `0.08 R` penalty from every single trade (`python scripts/run_friction_stress_test.py`):

| Extra Friction Penalty | Est. Extra Cost / Trade | Personal `$100k` Final | 12-Yr CAGR | Max DD | Prop Cash Wired (`$100k`) | Payout Checks | Blowouts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (As Modeled)** | Native engine models | **`$647,883`** | **`16.85%`** | **`9.67%`** | **`$154,595`** | **`82`** | **`0`** |
| **Extra +0.02 R / trade** | `+$4.80 / trade` | **`$450,018`** | **`13.35%`** | `12.03%` | **`$141,921`** | `74` | `2` |
| **Extra +0.04 R / trade** | `+$9.60 / trade` | **`$312,576`** | **`9.96%`** | `16.17%` | **`$121,010`** | `64` | `3` |
| **Extra +0.06 R / trade** | `+$14.40 / trade` | **`$217,107`** | **`6.67%`** | `20.12%` | **`$92,256`** | `49` | `3` |
| **Extra +0.08 R / trade** | `+$19.20 / trade` | **`$150,794`** | **`3.48%`** | `23.88%` | **`$79,813`** | `42` | `5` |

Even after subtracting an extreme additional **`0.08 R` (`~$19.20/trade`, `~$154,000+` extra fee drag)** across all `8,040` trades, the portfolio stays net profitable (`$150,794` compounding / `$79,813` prop cash extracted). Note that high-frequency, thinner-margin engines (**Engine 3: Fibo London**, `+0.039 R/trade`) are the most sensitive to extra slippage.
