# Prop Firm Risk & Capital Protection Policy (FundedNext / FTMO / Apex)

This policy enforces strict compliance with institutional prop firm drawdown limits across all **5 engines** (`8,040` trades, 2015–2026).

---

## 1. Core Rule Set ($100k Account)

| Metric | Prop Rule Limit | Portfolio Design | Actual 12-Year Worst Case | Safety Buffer |
| :--- | :---: | :---: | :---: | :---: |
| **Max Daily Loss** | **-5.00% (-$5,000)** | Fractional micro-sizing (`0.15%–0.40%`) | **-1.46% (-$1,457)** | **+3.54% (+$3,543)** |
| **Max Total Drawdown** | **-10.00% (-$10,000)** | 5 near-zero correlated engines | **-9.67% (Comp.) / $91,020 (Prop Min)** | **0 Blowouts in 12 Yrs** |
| **Phase 1 + Phase 2 Pass** | **+8% then +5%** | Baseline `1.0x` / Sprint `1.5x` | **89.8% (1.0x) / 79.4% (1.5x)** | Median `199d` / `107d` |

---

## 2. Non-Overlapping Session & Asset Architecture

To prevent simultaneous multi-trade drawdown stacking, engines are distributed across assets, timeframes, and liquidity windows:

```
02:30 AM ─── 05:00 AM EST  ──► Engine 3: Fibo London Variant B   [NQ  | 0.25%]
08:00 AM ─── 72h Limit     ──► Engine 1: Gold Daily Manipulation [XAU | 0.40%]
10:00 AM ─── 11:00 AM EST  ──► Engine 4A: Silver Bullet AM       [NQ  | 0.20%]
11:00 AM ─── 15:30 PM EST  ──► Engine 2: Dhairya 60/180 EMA 10RR [NQ  | 0.20%]
14:00 PM ─── 15:00 PM EST  ──► Engine 4B: Silver Bullet PM       [NQ  | 0.20%]
24H 1H Swing               ──► Engine 5: Gold 1H EMA 5/35 4RR    [XAU | 0.15%]
```

---

## 3. The 2% Payout Rinsing Mechanic

On funded accounts, compounding unrealized profit above the starting balance leaves profits exposed to drawdowns. Instead, we harvest gains mechanically:

- **Trigger:** Whenever funded account equity reaches **`$102,000.00` (+2.0% profit threshold)**.
- **Action:** Withdraw **80% profit split** to bank (`~$1,885` average check including winners that overshoot `$102k`).
- **Account Reset:** Baseline resets to `$100,000.00`, restarting the rinse cycle.
- **12-Year Outcome (2015–2026):** **82 payout checks**, **`$154,595.28` wired** on a single `$100k` account (**`$463,785.85`** on a `$300k` 3-account allocation) with **0 blown accounts** (`$91,019.75` historical lowest funded balance).
