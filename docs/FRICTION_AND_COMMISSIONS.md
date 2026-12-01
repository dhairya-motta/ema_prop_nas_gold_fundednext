# Institutional Friction, Spread & Slippage Sensitivity Audit

Every trade in the **Clean 3-Engine Core (`1,538` trades, 2015 – Oct 2026)** already includes native per-trade execution friction before calculating R-multiples.

---

## 1. Native Engine-Level Friction Modeling
- **Engine 1 — Gold Daily Manipulation (`234` trades):** Winning target reduced from `2.00 R` to **`1.97 R`** net for spread + commission.
- **Engine 2 — Dhairya 60/180 EMA (`684` trades):** Hard **`0.50` NQ point (`$10`/contract)** round-turn penalty + adverse opening gap slippage check.
- **Engine 3 — Gold 1H EMA 5/35 (`620` trades):** Hard **`$0.30/oz` (`$30`/lot)** round-turn friction deducted on every trade + opening gap check.

---

## 2. Extra Friction Sensitivity Matrix (`1,538` Trades, 2015 – Oct 2026)

On top of the native deductions above, we applied an *additional* `0.00 R` to `0.08 R` penalty per trade (`python scripts/run_friction_stress_test.py`):

| Extra Friction / Trade | Est. Extra Cost / Trade | Personal `$100k` Final | CAGR | Max DD | Prop Cash Wired (`$100k`) | Checks | Blowouts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline (`0.00 R` extra)** | Native models only | **`$242,723`** | **`7.85%`** | **`9.62%`** | **`$74,198`** | **`39`** | **`0`** |
| **`+0.02 R` / trade** | `+$4.80 / trade` | `$229,626` | `7.34%` | `10.27%` | `$68,619` | `34` | `0` |
| **`+0.04 R` / trade** | `+$9.60 / trade` | `$217,236` | `6.84%` | `10.92%` | `$72,427` | `37` | `1` |
| **`+0.06 R` / trade** | `+$14.40 / trade` | `$205,514` | `6.33%` | `11.57%` | `$67,956` | `35` | `1` |
| **`+0.08 R` / trade** | `+$19.20 / trade` | `$194,425` | `5.83%` | `12.21%` | `$63,602` | `33` | `1` |

Because all three surviving engines carry high per-trade expectancy (`+0.240 R` to `+0.418 R` mean R), even an extreme extra `+$19.20/trade` surcharge preserves strong profitability (`$194,425` compounding / `$63,602` prop cash wired).
