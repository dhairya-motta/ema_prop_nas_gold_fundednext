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
