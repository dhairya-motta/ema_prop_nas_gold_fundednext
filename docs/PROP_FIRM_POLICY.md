# Prop Firm Risk & Capital Protection Policy (FundedNext Static `$100k`)

This policy enforces strict compliance with **FundedNext Static DD** rules across the **Clean 3-Engine Core** (`1,538` zero-lookahead, friction-adjusted trades, **2015 – Oct 2026**, evaluated strictly on realized close order `exit_dt`).

---

## 1. Core Rule Set (`$100k` Account | `0.35% / 0.15% / 0.15%` Risk Weights)

| Metric | Prop Rule Limit | Portfolio Design | Actual `11.73`-Yr Result (`exit_dt`) |
| :--- | :---: | :---: | :---: |
| **Max Daily Loss** | **`-5.00% (-$5,000)`** | Micro-sized across 2 assets & 3 timeframes | **0 daily breaches** (`-2.70%` worst month DD) |
| **Max Total Drawdown** | **`-10.00% (-$10,000)`** | Near-zero daily cross-correlation (`-0.014` to `+0.038`) | **`$89,876` in Oct 2022 (`1` reset + `$499` Eval re-pass)** |
| **Phase 1 + Phase 2 Pass** | **`+8%` then `+5%`** | `1.0x` Base / `1.5x` Sprint / `2.0x` Hyper | **`99.1%` / `94.9%` / `86.7%`** |

> **Strict Zero-Blowout Sizing Option:** Trimming per-trade risk slightly to **`0.30% / 0.13% / 0.13%`** keeps minimum funded balance at **`$91,263` (`0` resets)** across the entire `11.73`-year history, returning `34` checks (`$64,110` on `$100k` / `$192,331` on `$300k`).

---

## 2. The 2% Payout Rinsing Mechanic

- **Trigger:** Whenever funded account equity reaches **`$102,000.00` (+2.0% threshold)**.
- **Action:** Withdraw **80% profit split** to bank (`$1,899.67` average check) and reset balance to `$100,000.00`.
- **2015 – Oct 2026 Outcome (`0.35% / 0.15% / 0.15%` w/ Oct 2022 Reset):** **`37` payout checks**, **`$70,287.82` gross (`$69,788.82` net after `$499` fee)** on `$100k` (**`$209,366.47` net** on `$300k`).
