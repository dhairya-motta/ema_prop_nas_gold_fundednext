# Prop Firm Execution & Risk Policy (`FundedNext Static $100k / $300k`)

All prop simulations enforce FundedNext 2-Step Static mechanics across **`2015-01-02` to `2026-11-13` (`11.86` yrs, `exit_dt` close order)** starting in **Phase 1 on Day 1** (`-$499` upfront + `-$499` per breach):

- **Evaluation Rules:** Phase 1 `+8.0%` (`$108,000`) → Phase 2 `+5.0%` (`$105,000`).
- **Hard Breaches:** `-10.0%` Static floor (`<= $90,000`) **or** `-5.0%` Daily Loss (`-$5,000` intra-day drop). *(Max single-day drop in backtest: `1.13%` at `1.0×` Funded; `0` daily breaches).*
- **Payout Cooldown & Split:** First payout unlocks after **`21` calendar days** funded; subsequent payouts every **`14` calendar days**, triggered at **`>= $102,000`** (`+2%` buffer), withdrawing `80%` profit above `$100k`.

---

## 1. Asymmetric `P1 → P2 → Funded` Versions (`Start-in-P1` Historical + `5,000`-Path Trade-Exact MC)

| Version | `P1` Mult | `P2` Mult | Funded Mult (`GM / EMA`) | Hist Net (`$100k`) | `$300k / mo` Avg | **MC Mean (`$100k`)** | MC `P5 → P95` | Avg Resets (`12y`) | `% Time Funded` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **V1 (Max Safety)** | `2.5×` | `2.0×` | **`1.00×`** (`0.35% / 0.15%`) | **`$131,583`** | **`$2,773/mo`** | `$127,718` | `$93.2k → $163.6k` | `0.70` | **95.1%** |
| **V2a (Mild+)** | `3.0×` | `2.0×` | **`1.25×`** (`0.44% / 0.188%`) | `$165,530` | `$3,488/mo` | `$161,607` | `$118.1k → $206.0k` | `1.65` | 93.5% |
| **V2b (Little Aggr ★)** | `3.0×` | `2.5×` | **`1.50×`** (`0.525% / 0.225%`) | **`$206,338`** | **`$4,348/mo`** | **`$195,684`** | `$143.0k → $249.4k` | `3.11` | **91.1%** |
| **V2c (Med Aggr)** | `3.5×` | `2.5×` | **`1.75×`** (`0.61% / 0.263%`) | `$236,282` | `$4,979/mo` | `$230,224` | `$170.8k → $294.0k` | `5.08` | 88.7% |
| **V2d (Full 2× ★)** | `3.5×` | `2.5×` | **`2.00×`** (`0.70% / 0.30%`) | **`$279,171`** | **`$5,883/mo`** | **`$260,536`** | `$191.4k → $332.5k` | `7.17` | **84.8%** |

---

## 2. Rolling Daily Eval Matrix (`3,063` Daily Starts, `2015–Sep 2026`)

| `P1 → P2` Setting | Full Pass Rate | `P1` Pass | `P2` Survival (`Keep \| P1`) | Median Days (`P1 + P2`) | Cost / Funded |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `1.0× / 1.0×` Base | `94.7%` | `98.4%` | `96.3%` | `314d` (`193d + 99d`) | `$527` |
| **`2.5× / 2.0×` (`V1` Safe)** | **`77.2%`** | `83.0%` | **`93.0%`** | **`119d`** (`62d + 40d`) | **`$646`** |
| **`3.0× / 2.0×`** *(3.4 mo)* | **`74.2%`** | `79.2%` | **`93.6%`** | **`103d`** (`48d + 40d`) | **`$673`** |
| **`3.0× / 2.5×` (`V2b`)** | **`71.5%`** | `79.2%` | `90.2%` | **`90d`** (`47d + 30d`) | `$698` |
| **`3.5× / 2.5×` (`V2d`)** | **`67.3%`** | `75.1%` | `89.6%` | **`79d`** (`37d + 30d`) | `$741` |
| `4.0× / 2.5×` *(Sprint)* | `64.8%` | `72.8%` | `89.1%` | `71d` (`33d + 30d`) | `$770` |

---

## 3. Final Chosen Blueprint: `V2b-FloatSafe` (`2.25× P1 → 2.0× P2 → 1.50× Funded`)

> **Why `2.25× P1` replaces `3.0× P1`:** Hourly continuous floating-equity monitoring (`docs/FORENSIC_AUDIT_AND_ROBUSTNESS.md`) showed `3.0× P1` hits `-$5,398..-$6,187` on tail days against FundedNext's `-$5,000` floating daily loss rule (`3` eval fails under hourly continuous monitoring, `$142,496` net). **`2.25× P1` (max floating drop `-$4,092..-$4,124`) and `2.0× P1` (`-$3,638`, zero eval fails)** keep every day safely inside the `-$5,000` floating rule and earn `$145,719–$147,124` continuous-floating (`$199,607` closed-trade historical / `$566,839` 5k MC median on `$300k`).

| Stage | `V2b-FloatSafe ★` Mult | Gold Manip Risk (`$100k`) | Each of 4 EMA Engines (`$100k`) | Capital / Outlay Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Phase 1 (`+8.0%`)** | **`2.25×`** *(or `2.00×` 0-Fail)* | **`0.788%` (`$788`)** | **`0.338%` (`$338`)** | Day-1 fee: **`$499`** per `$100k` (`$1,497` for `3 × $100k`); keep `$1,497` reserve |
| **Phase 2 (`+5.0%`)** | **`2.00×`** | **`0.700%` (`$700`)** | **`0.300%` (`$300`)** | Zero extra fee upon Phase 1 pass (`93.1%` historical & MC `P2\|P1`) |
| **Funded (`21d/14d`, `80%`)** | **`1.50×`** | **`0.525%` (`$525`)** | **`0.225%` (`$225`)** | `86` closed checks (`$2,356` avg), **`$199,607`** net (`$4,206/mo` @ `$300k`); max Funded floating drop `-$3,027` |

- **`V2b-FloatSafe` (`2.25×/2.0× → 1.50×`) Dedicated MC:** `84.1%` clean first-try pass (`90.3%` P1, `93.1%` P2|P1), `117.4d` clean median (`59.4d + 40.6d`), **`133.3d`** until Funded #1 w/ retries (`$499` med / `$596` mean fees); `11.83-Yr` Career `5k MC` = **`79` checks** (`$2,171` single check med), **`$1,497`** fees med (`$4,491` @300k), **`$188,946`** net med (`$566,839` / **`$3,992/mo`** on `$300k`, `88.4%` funded).

*(Closed-trade `V2b` reference `3.0× / 2.5× → 1.50×` breakdown preserved below for completeness.)*

---

## 4. Closed-Trade `V2b` Reference (`3.0× P1 / 2.5× P2 → 1.50×`) Trade-Exact MC (`scripts/run_monte_carlo_evals.py`)

### A. Time Required to Pass Eval (`10,000` Trade-Exact Block-Bootstrap Paths, Calendar Days)

| Eval Metric | `P10` | `P25` | **Median (`P50`)** | `Mean` | `P75` | `P90` | Pass Rate / Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Phase 1 Pass Time (`3.0×`, `+8%`)** | `11.6d` | `20.3d` | **`37.7d`** | `52.2d` | `69.6d` | `110.2d` | `84.4%` single-try `P1` pass rate |
| **Phase 2 Pass Time (`2.5×`, `+5%`)** | `7.2d` | `14.5d` | **`27.5d`** | `42.5d` | `56.5d` | `97.1d` | `89.6%` `P2 \| P1` survival rate |
| **Total Eval Days (Clean Single Try)** | `31.9d` | `49.3d` | **`79.7d`** | `94.4d` | `124.6d` | `176.0d` | `75.6%` first-try full pass rate |
| **Until Funded #1 (Retrying `$499`)** | `36.2d` | `58.0d` | **`98.6d`** | `123.7d` | `162.3d` | `243.5d` | Med `1×` attempt (`$499`), Mean `1.33×` (`$663`), `P90 = $998` |

### B. Payouts, Check Size & Fees Paid Across Horizons (`5,000` Trade-Exact Paths, `21d/14d` Rule)

| Horizon | Payouts Med (`P25–P75`, Mean) | Single Check Med (`Mean`) | `$100k` Gross Med | **`$100k` Fees Med** (`Mean`) | **`$100k` Net Med** (`P10 → P90`) | **`$300k` Net Med** (`$/mo`) | `P(Net>0)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1-Yr` (`12m`)** | **`5`** (`3–7`, `5.0`) | **`$2,198`** (`$2,496`) | `$11,793` | **`$499`** (`$700`) | **`$11,089`** (`$1,272 → $22,861`) | **`$33,268`** (`$2,772/mo`) | `92.6%` |
| **`2-Yr` (`24m`)** | **`12`** (`9–15`, `12.0`) | **`$2,184`** (`$2,457`) | `$28,750` | **`$499`** (`$835`) | **`$27,927`** (`$12,843 → $45,091`) | **`$83,781`** (`$3,491/mo`) | `99.7%` |
| **`5-Yr` (`60m`)** | **`33`** (`28–38`, `33.2`) | **`$2,175`** (`$2,433`) | `$80,551` | **`$998`** (`$1,198`) | **`$79,366`** (`$53,890 → $106,404`) | **`$238,098`** (`$3,968/mo`) | `100.0%` |
| **`11.83-Yr` (`142m`)** | **`81`** (`73–89`, `81.2`) | **`$2,170`** (`$2,426`) | `$196,376` | **`$1,996`** (`$2,048`) | **`$194,352`** (`$154,657 → $236,238`) | **`$583,055`** (`$4,106/mo`) | `100.0%` |

*(Time to first Funded payout check from Day 1 starting in Phase 1 converges to a **median of `152` calendar days (~`5.0` months)** across `5-Yr` / `11.83-Yr` paths; `139d` conditional among `1-Yr` paths that pay within 12 months. `11.83-Yr` median resets: `3`, mean `3.10`; `$300k` fees med: `$5,988`, mean: `$6,144`.)*

![V2b Final Blueprint Monte Carlo](../artifacts/v2b_final_blueprint_monte_carlo.png)
