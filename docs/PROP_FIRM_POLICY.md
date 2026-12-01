# Prop Firm Risk & Capital Protection Policy (FundedNext / FTMO / Apex)

This policy enforces strict compliance with institutional prop firm drawdown limits across the **Clean 3-Engine Core** (`1,538` zero-lookahead, friction-adjusted trades, **2015 – Oct 2026**).

---

## 1. Core Rule Set (`$100k` Account | `0.35% / 0.15% / 0.15%` Risk Weights)

| Metric | Prop Rule Limit | Portfolio Design | Actual `11.73`-Yr Worst Case | Safety Buffer |
| :--- | :---: | :---: | :---: | :---: |
| **Max Daily Loss** | **`-5.00% (-$5,000)`** | Micro-sized across 2 assets & 3 timeframes | **`-0.83% (-$825.13)`** | **`+4.17% (+$4,175)`** |
| **Max Total Drawdown** | **`-10.00% (-$10,000)`** | Near-zero daily cross-correlation (`-0.014` to `+0.038`) | **`-9.62%` (Comp.) / `$91,767` (Prop Min)** | **`0` Blowouts** (`+$1,767` buffer) |
| **Phase 1 + Phase 2 Pass** | **`+8%` then `+5%`** | `1.0x` Base / `1.5x` Sprint / `2.0x` Hyper | **`99.1%` / `94.9%` / `86.7%`** | High survival; slower pass due to lower trade frequency |

---

## 2. The 2% Payout Rinsing Mechanic

On funded accounts, compounding unrealized gains above `$100,000` exposes accrued profits to drawdowns. Instead:

- **Trigger:** Whenever funded account equity reaches **`$102,000.00` (+2.0% threshold)**.
- **Action:** Withdraw **80% profit split** to bank (`$1,902.50` average check including winners that overshoot `$102k`).
- **Account Reset:** Balance resets to `$100,000.00`, restarting the rinse cycle.
- **2015 – Oct 2026 Outcome:** **`39` payout checks**, **`$74,197.69` wired** on a single `$100k` account (**`$222,593.08`** on a `$300k` 3-account allocation) with **`0` blown accounts** (`$91,766.55` minimum funded balance).
