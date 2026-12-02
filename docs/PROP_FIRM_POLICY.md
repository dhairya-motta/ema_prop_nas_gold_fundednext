# Prop Firm Execution & Risk Policy (`FundedNext Static $100k / $300k` | 6-Engine `Config E + JPX 30m`)

All prop simulations enforce FundedNext 2-Step Static mechanics across **`2015-01-02` to `2026-11-13` (`11.86` yrs, `4,080` trades in `exit_dt` close order)** starting in **Phase 1 on Day 1** (`-$499` upfront + `-$499` per breach):

- **Evaluation Rules:** Phase 1 `+8.0%` (`$108,000`) → Phase 2 `+5.0%` (`$105,000`).
- **Hard Breaches:** `-10.0%` Static floor (`<= $90,000`) **or** `-5.0%` Daily Loss (`-$5,000` intra-day drop).
- **Payout Cooldown & Split:** First payout unlocks after **`21` calendar days** funded; subsequent payouts every **`14` calendar days**, triggered at **`>= $102,000`** (`+2%` buffer), withdrawing `80%` profit above `$100k`.

---

## 1. Asymmetric `P1 → P2 → Funded` Versions (`Start-in-P1` Historical + `5,000`-Path Trade-Exact MC)

| Version | `P1` Mult | `P2` Mult | Funded Mult (`GM / 5 EMAs`) | Hist Net (`$100k`) | `$300k / mo` Avg | **MC Mean (`$100k`)** | MC `P5 → P95` (`$100k`) | Avg Resets (`12y`) | `% Career Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1 (Safe Base)** | `2.5×` | `2.0×` | **`1.00×`** (`0.35% / 0.15%`) | **`$154,931`** | **`$3,265/mo`** | `$151,198` | `$111.1k → $192.6k` | `1.11` | **95.0%** |
| **V2a (Mild+)** | `3.0×` | `2.0×` | **`1.25×`** (`0.44% / 0.188%`) | `$194,465` | `$4,098/mo` | `$190,863` | `$141.0k → $242.1k` | `2.58` | 92.7% |
| **V2b-Zero (0-Fail)** | `2.0×` | `2.0×` | **`1.50×`** (`0.525% / 0.225%`) | `$222,055` | `$4,680/mo` | `$221,772` | `$158.3k → $284.5k` | `3.72` | 86.1% |
| **V2b-FloatSafe ★** | **`2.25×`** | **`2.0×`** | **`1.50×`** (`0.525% / 0.225%`) | **`$222,055`** | **`$4,680/mo`** | **`$224,220`** | **`$163.4k → $288.2k`** | `3.91` | **87.0%** |
| **V2b (Closed Ref)** | `3.0×` | `2.5×` | **`1.50×`** (`0.525% / 0.225%`) | **`$237,632`** | **`$5,008/mo`** | **`$231,295`** | `$171.0k → $293.7k` | `4.60` | **90.0%** |
| **V2c (Med Aggr)** | `3.5×` | `2.5×` | **`1.75×`** (`0.61% / 0.263%`) | `$278,119` | `$5,861/mo` | `$271,699` | `$204.1k → $341.5k` | `7.39` | 87.2% |
| **V2d (Full 2× ★)** | `3.5×` | `2.5×` | **`2.00×`** (`0.70% / 0.30%`) | **`$322,466`** | **`$6,796/mo`** | **`$307,663`** | `$228.7k → $390.2k` | `10.01` | **83.2%** |

---

## 2. Rolling Daily Eval Matrix (`3,063` Daily Starts — 1 Account Bought Every Trading Day, `2015–Sep 2026`)

| `P1 → P2` Setting | Full Pass Rate | `P1` Pass | `Keep P2 \| P1` | Median Days (`P1 + P2`) | Cost / Funded |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1.0× / 1.0×` Base | `96.3%` | `99.1%` | `97.2%` | `285d` (`171d + 71d`) | `$518` |
| `2.0× / 2.0×` *(ZeroFail)* | `77.4%` | `86.2%` | `89.8%` | `124d` (`69d + 31d`) | `$645` |
| **`2.25× / 2.0×` (`FINAL FINAL FloatSafe ★`)** | **`74.8%`** | **`83.2%`** | **`89.8%`** | **`108d`** (`60d + 31d`) | **`$667`** |
| **`2.5× / 2.0×` (`V1` Safe Base)** | `72.4%` | `80.0%` | `90.5%` | `98d` (`51d + 31d`) | `$689` |
| `3.0× / 2.0×` *(Sweet)* | `69.5%` | `76.4%` | `91.0%` | `87d` (`41d + 32d`) | `$718` |
| `3.0× / 2.5×` (`V2b ClosedRef`) | `67.7%` | `76.5%` | `88.5%` | `77d` (`42d + 26d`) | `$737` |
| `3.5× / 2.5×` (`V2d`) | `63.5%` | `72.0%` | `88.2%` | `69d` (`35d + 25d`) | `$786` |
| `4.0× / 2.5×` *(Sprint)* | `60.4%` | `68.4%` | `88.3%` | `63d` (`31d + 25d`) | `$826` |

---

## 3. Final Chosen Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

> **1-Hour Continuous Floating Audit (`2015–2026`, all 6 engines):** `3.0× P1` breaches `-$5,000` (`-$5,117` worst day, `-$5,048` P1, `4` eval fails). **`2.25× P1 → 2.0× P2 → 1.50× Funded` keeps worst intra-day floating drop at `-$4,327` (`-$4,273` P1, `-$3,633` Funded)** — safely under FundedNext's `-$5,000` floating rule (`0` eval fails).

### A. Time Required to Pass Eval (`10,000` Trade-Exact Block-Bootstrap Paths, Calendar Days)

| Eval Metric (`2.25× P1 / 2.0× P2`) | `P10` | `P25` | **Median (`P50`)** | `Mean` | `P75` | `P90` | Pass Rate / Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Phase 1 Pass Time (`2.25×`, `+8%`)** | `14.5d` | `26.1d` | **`49.3d`** | `66.2d` | `88.4d` | `140.6d` | `88.1%` single-try `P1` pass rate |
| **Phase 2 Pass Time (`2.00×`, `+5%`)** | `7.2d` | `15.9d` | **`31.9d`** | `48.5d` | `63.8d` | `110.2d` | `91.9%` `P2 \| P1` survival rate |
| **Total Eval Days (Clean Single Try)** | `37.7d` | `60.9d` | **`95.7d`** | `115.0d` | `150.7d` | `217.4d` | `80.9%` first-try full pass rate |
| **Until Funded #1 (Retrying `$499`)** | `42.0d` | `68.1d` | **`114.5d`** | `141.7d` | `187.0d` | `276.8d` | Med `1×` (`$499`), Mean `1.24×` (`$620`), `P90 = $998` |

### B. Payouts, Check Size & Fees Paid Across Horizons (`5,000` Trade-Exact Paths, `21d/14d` Rule)

| Horizon | Payouts Med (`P25–P75`, Mean) | Single Check Med (`Mean`) | `$100k` Gross Med | **`$100k` Fees Med** (`Mean`) | **`$100k` Net Med** (`P10 → P90`) | **`$300k` Net Med** (`$/mo`) | `P(Net>0)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1-Yr` (`12m`)** | **`5`** (`3–7`, `5.1`) | **`$2,290`** (`$2,677`) | `$12,600` | **`$499`** (`$684`) | **`$11,972`** (`$846 → $25,415`) | **`$35,917`** (`$2,993/mo`) | `90.9%` |
| **`2-Yr` (`24m`)** | **`12`** (`9–16`, `12.6`) | **`$2,268`** (`$2,631`) | `$32,262` | **`$499`** (`$849`) | **`$31,501`** (`$14,037 → $51,257`) | **`$94,502`** (`$3,938/mo`) | `99.6%` |
| **`5-Yr` (`60m`)** | **`35`** (`30–41`, `35.4`) | **`$2,263`** (`$2,606`) | `$91,812` | **`$998`** (`$1,327`) | **`$90,644`** (`$60,500 → $122,176`) | **`$271,933`** (`$4,532/mo`) | `100.0%` |
| **`11.83-Yr` (`142m`)** | **`87`** (`78–96`, `86.8`) | **`$2,258`** (`$2,597`) | `$225,143` | **`$2,495`** (`$2,461`) | **`$222,583`** (`$174,478 → $271,955`) | **`$667,750`** (`$4,702/mo`) | `100.0%` |

![V2b Final Blueprint Monte Carlo](../artifacts/v2b_final_blueprint_monte_carlo.png)
