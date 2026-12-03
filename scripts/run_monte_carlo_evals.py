import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

try:
    from numba import njit
except ImportError:
    def njit(func):
        return func


@njit
def _sim_asym_evals_nb(start_days, entry_days, exit_days, base_r, m1, m2):
    m = len(start_days)
    n = len(exit_days)
    outcomes = np.zeros(m, dtype=np.int32)
    d_p1 = np.full(m, -1, dtype=np.int32)
    d_p2 = np.full(m, -1, dtype=np.int32)
    d_tot = np.full(m, -1, dtype=np.int32)
    ptr = 0
    for j in range(m):
        d0 = start_days[j]
        while ptr < n and entry_days[ptr] < d0:
            ptr += 1
        phase = 1
        bal = 100000.0
        cur_d = -1
        day_start = 100000.0
        out = 0
        p1_done_day = -1
        for k in range(ptr, n):
            if entry_days[k] < d0:
                continue
            d = exit_days[k]
            if d != cur_d:
                cur_d = d
                day_start = bal
            bal += 100000.0 * (base_r[k] * (m1 if phase == 1 else m2))
            if bal <= 90000.0 or (day_start - bal) >= 5000.0:
                out = -phase
                break
            if phase == 1 and bal >= 108000.0:
                p1_done_day = d
                d_p1[j] = d - d0
                phase = 2
                bal = 100000.0
                day_start = 100000.0
            elif phase == 2 and bal >= 105000.0:
                out = 1
                d_p2[j] = d - p1_done_day
                d_tot[j] = d - d0
                break
        outcomes[j] = out
    return outcomes, d_p1, d_p2, d_tot


@njit
def _sim_trade_mc_lifecycle_nb(t_rets, d_start, d_end, n_bd, n_blocks, m1, m2, m_fund, n_sim, seed):
    max_start = n_bd - 21
    nets = np.zeros(n_sim, dtype=np.float64)
    chks = np.zeros(n_sim, dtype=np.int32)
    bln_fd = np.zeros(n_sim, dtype=np.int32)
    bln_ev = np.zeros(n_sim, dtype=np.int32)
    fd_pct = np.zeros(n_sim, dtype=np.float64)
    np.random.seed(seed)
    total_days = n_blocks * 21

    for s in range(n_sim):
        phase = 1
        b = 100000.0
        fees = 499.0
        cash = 0.0
        c_cnt = 0
        bf = 0
        be = 0
        fd = False
        td_since_pay = 0
        fd_days = 0
        for _ in range(n_blocks):
            b0 = np.random.randint(0, max_start)
            for dd in range(21):
                day_i = b0 + dd
                day_open_bal = b
                td_since_pay += 1
                if phase == 3:
                    fd_days += 1
                for ti in range(d_start[day_i], d_end[day_i]):
                    mult = m1 if phase == 1 else (m2 if phase == 2 else m_fund)
                    b += 100000.0 * (t_rets[ti] * mult)
                    if b <= 90000.0 or (day_open_bal - b) >= 5000.0:
                        if phase == 3:
                            bf += 1
                        else:
                            be += 1
                        fees += 499.0
                        phase = 1
                        b = 100000.0
                        day_open_bal = 100000.0
                        fd = False
                        td_since_pay = 0
                        continue
                    if phase == 1 and b >= 108000.0:
                        phase = 2
                        b = 100000.0
                        day_open_bal = 100000.0
                    elif phase == 2 and b >= 105000.0:
                        phase = 3
                        b = 100000.0
                        day_open_bal = 100000.0
                        fd = False
                        td_since_pay = 0
                    elif phase == 3:
                        req_td = 10 if fd else 15
                        if b >= 102000.0 and td_since_pay >= req_td:
                            cash += (b - 100000.0) * 0.80
                            c_cnt += 1
                            b = 100000.0
                            day_open_bal = 100000.0
                            fd = True
                            td_since_pay = 0
        nets[s] = cash - fees
        chks[s] = c_cnt
        bln_fd[s] = bf
        bln_ev[s] = be
        fd_pct[s] = fd_days / total_days * 100.0
    return nets, chks, bln_fd, bln_ev, fd_pct


@njit
def _sim_v2b_eval_time_mc_nb(t_rets, d_start, d_end, n_bd, m1, m2, n_sim, seed):
    max_start = n_bd - 21
    np.random.seed(seed)
    single_out = np.zeros(n_sim, dtype=np.int32)
    single_p1_td = np.full(n_sim, -1, dtype=np.int32)
    single_p2_td = np.full(n_sim, -1, dtype=np.int32)
    single_tot_td = np.full(n_sim, -1, dtype=np.int32)
    retry_tot_td = np.zeros(n_sim, dtype=np.int32)
    retry_attempts = np.zeros(n_sim, dtype=np.int32)

    for s in range(n_sim):
        phase = 1
        b = 100000.0
        cur_td = 0
        p1_done_td = -1
        attempts = 1
        first_recorded = False
        max_blocks = 240
        for _ in range(max_blocks):
            b0 = np.random.randint(0, max_start)
            done = False
            for dd in range(21):
                day_i = b0 + dd
                day_open = b
                cur_td += 1
                for ti in range(d_start[day_i], d_end[day_i]):
                    b += 100000.0 * (t_rets[ti] * (m1 if phase == 1 else m2))
                    if b <= 90000.0 or (day_open - b) >= 5000.0:
                        if not first_recorded:
                            single_out[s] = -phase
                            first_recorded = True
                        attempts += 1
                        phase = 1
                        b = 100000.0
                        day_open = 100000.0
                        p1_done_td = -1
                        continue
                    if phase == 1 and b >= 108000.0:
                        p1_done_td = cur_td
                        if not first_recorded:
                            single_p1_td[s] = cur_td
                        phase = 2
                        b = 100000.0
                        day_open = 100000.0
                    elif phase == 2 and b >= 105000.0:
                        if not first_recorded:
                            single_out[s] = 1
                            single_p2_td[s] = cur_td - p1_done_td
                            single_tot_td[s] = cur_td
                            first_recorded = True
                        retry_tot_td[s] = cur_td
                        retry_attempts[s] = attempts
                        done = True
                        break
                if done:
                    break
            if done:
                break
    return single_out, single_p1_td, single_p2_td, single_tot_td, retry_tot_td, retry_attempts


@njit
def _sim_v2b_horizon_mc_nb(t_rets, d_start, d_end, n_bd, n_blocks, m1, m2, m_fund, n_sim, seed):
    max_start = n_bd - 21
    np.random.seed(seed)
    nets = np.zeros(n_sim, dtype=np.float64)
    gross = np.zeros(n_sim, dtype=np.float64)
    fees_arr = np.zeros(n_sim, dtype=np.float64)
    chks = np.zeros(n_sim, dtype=np.int32)
    bln_fd = np.zeros(n_sim, dtype=np.int32)
    bln_ev = np.zeros(n_sim, dtype=np.int32)
    fd_pct = np.zeros(n_sim, dtype=np.float64)
    first_pay_td = np.full(n_sim, -1, dtype=np.int32)
    max_chk = n_sim * 300
    chk_vals = np.zeros(max_chk, dtype=np.float64)
    chk_ptr = 0
    total_days = n_blocks * 21

    for s in range(n_sim):
        phase = 1
        b = 100000.0
        fees = 499.0
        cash = 0.0
        c_cnt = 0
        bf = 0
        be = 0
        fd = False
        td_since_pay = 0
        fd_days = 0
        elapsed_td = 0
        for _ in range(n_blocks):
            b0 = np.random.randint(0, max_start)
            for dd in range(21):
                day_i = b0 + dd
                day_open_bal = b
                elapsed_td += 1
                td_since_pay += 1
                if phase == 3:
                    fd_days += 1
                for ti in range(d_start[day_i], d_end[day_i]):
                    mult = m1 if phase == 1 else (m2 if phase == 2 else m_fund)
                    b += 100000.0 * (t_rets[ti] * mult)
                    if b <= 90000.0 or (day_open_bal - b) >= 5000.0:
                        if phase == 3:
                            bf += 1
                        else:
                            be += 1
                        fees += 499.0
                        phase = 1
                        b = 100000.0
                        day_open_bal = 100000.0
                        fd = False
                        td_since_pay = 0
                        continue
                    if phase == 1 and b >= 108000.0:
                        phase = 2
                        b = 100000.0
                        day_open_bal = 100000.0
                    elif phase == 2 and b >= 105000.0:
                        phase = 3
                        b = 100000.0
                        day_open_bal = 100000.0
                        fd = False
                        td_since_pay = 0
                    elif phase == 3:
                        req_td = 10 if fd else 15
                        if b >= 102000.0 and td_since_pay >= req_td:
                            payout = (b - 100000.0) * 0.80
                            cash += payout
                            if chk_ptr < max_chk:
                                chk_vals[chk_ptr] = payout
                                chk_ptr += 1
                            if first_pay_td[s] < 0:
                                first_pay_td[s] = elapsed_td
                            c_cnt += 1
                            b = 100000.0
                            day_open_bal = 100000.0
                            fd = True
                            td_since_pay = 0
        nets[s] = cash - fees
        gross[s] = cash
        fees_arr[s] = fees
        chks[s] = c_cnt
        bln_fd[s] = bf
        bln_ev[s] = be
        fd_pct[s] = fd_days / total_days * 100.0
    return nets, gross, fees_arr, chks, bln_fd, bln_ev, fd_pct, first_pay_td, chk_vals[:chk_ptr]


@njit
def _sim_personal_mc_nb(t_rets, d_start, d_end, n_bd, n_blocks, mult, n_sim, seed):
    max_start = n_bd - 21
    np.random.seed(seed)
    end_eq = np.zeros(n_sim, dtype=np.float64)
    max_dds = np.zeros(n_sim, dtype=np.float64)
    cagrs = np.zeros(n_sim, dtype=np.float64)
    yrs = n_blocks / 12.0

    for s in range(n_sim):
        b = 100000.0
        pk = 100000.0
        mdd = 0.0
        for _ in range(n_blocks):
            b0 = np.random.randint(0, max_start)
            for dd in range(21):
                day_i = b0 + dd
                for ti in range(d_start[day_i], d_end[day_i]):
                    b *= (1.0 + t_rets[ti] * mult)
                    if b > pk:
                        pk = b
                    dd_cur = (b - pk) / pk
                    if dd_cur < mdd:
                        mdd = dd_cur
        end_eq[s] = b
        max_dds[s] = mdd * 100.0
        cagrs[s] = ((b / 100000.0) ** (1.0 / yrs) - 1.0) * 100.0
    return end_eq, max_dds, cagrs


def _print_eval_time_mc(title, base_ret, d_start, d_end, n_bd, m1, m2, td_to_cal, seed):
    print(f"\n{title}")
    s_out, s_p1, s_p2, s_tot, r_tot, r_att = _sim_v2b_eval_time_mc_nb(base_ret, d_start, d_end, n_bd, m1, m2, 10000, seed)
    pass_mask = s_out == 1
    p1_pass_mask = (s_out == 1) | (s_out == -2)
    single_full_rate = np.mean(pass_mask) * 100.0
    single_p1_rate = np.mean(p1_pass_mask) * 100.0
    single_p2_given_p1 = np.sum(pass_mask) / np.sum(p1_pass_mask) * 100.0

    p1_cal = s_p1[p1_pass_mask] * td_to_cal
    p2_cal = s_p2[pass_mask] * td_to_cal
    tot_cal = s_tot[pass_mask] * td_to_cal
    retry_cal = r_tot[r_tot > 0] * td_to_cal
    retry_fees_100k = r_att[r_tot > 0] * 499.0

    for name, arr in [
        ("Phase 1 Pass Days (Clean)", p1_cal),
        ("Phase 2 Pass Days (Clean)", p2_cal),
        ("Total Eval Days (Single-Try)", tot_cal),
        ("Until Funded #1 Days (w/ Retries)", retry_cal),
    ]:
        q = np.percentile(arr, [10, 25, 50, 75, 90])
        print(
            f"  {name:34s} | P10={q[0]:5.1f}d | P25={q[1]:5.1f}d | MED={q[2]:5.1f}d | "
            f"MEAN={np.mean(arr):5.1f}d | P75={q[3]:5.1f}d | P90={q[4]:5.1f}d"
        )
    fq = np.percentile(retry_fees_100k, [25, 50, 75, 90])
    print(
        f"  First-Try Rates: Full={single_full_rate:.1f}% (P1={single_p1_rate:.1f}%, P2|P1={single_p2_given_p1:.1f}%) | "
        f"Attempts to Fund: Mean={np.mean(r_att[r_tot>0]):.2f}x (Med={int(np.median(r_att[r_tot>0]))}x) | "
        f"Fees to Fund #1 ($100k): P25=${fq[0]:,.0f} Med=${fq[1]:,.0f} Mean=${np.mean(retry_fees_100k):,.0f} "
        f"P75=${fq[2]:,.0f} P90=${fq[3]:,.0f}"
    )
    return tot_cal, retry_cal


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_10engine_portfolio_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
    df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)
    df['entry_date'] = df['entry_dt'].dt.normalize()
    df['exit_date'] = df['exit_dt'].dt.normalize()
    df = df.sort_values('exit_dt').reset_index(drop=True)
    df['base_ret'] = df['r_mult'] * df['risk_weight']

    all_bdays = pd.bdate_range('2015-01-05', '2026-09-30').to_numpy(dtype='datetime64[D]')
    day_int = (df['exit_date'].to_numpy(dtype='datetime64[D]') - np.datetime64('2015-01-01')).astype(np.int32)
    entry_int = (df['entry_date'].to_numpy(dtype='datetime64[D]') - np.datetime64('2015-01-01')).astype(np.int32)
    start_ints = (all_bdays - np.datetime64('2015-01-01')).astype(np.int32)
    base_ret = df['base_ret'].to_numpy(dtype=np.float64)

    print("1. ROLLING DAILY ASYMMETRIC EVALS (`3,063` Daily Starts, `2015-01..2026-09`):")
    for lbl, m1, m2 in [
        ("1.0x / 1.0x (Base)",           1.0,  1.0),
        ("2.0x / 2.0x (ZeroFail)",       2.0,  2.0),
        ("2.25x / 2.0x (FloatSafe*)",    2.25, 2.0),
        ("2.5x P1 / 2.0x P2 (Safe)",     2.5,  2.0),
        ("3.0x P1 / 2.0x P2 (Sweet)",    3.0,  2.0),
        ("3.0x P1 / 2.5x P2 (V2b Ref)",  3.0,  2.5),
        ("3.5x P1 / 2.5x P2 (V2d)",      3.5,  2.5),
        ("4.0x P1 / 2.5x P2 (Sprint)",   4.0,  2.5),
    ]:
        outs, dp1, dp2, dtot = _sim_asym_evals_nb(start_ints, entry_int, day_int, base_ret, m1, m2)
        n_dec = int(np.sum(outs != 0))
        n_pass = int(np.sum(outs == 1))
        n_fail_p1 = int(np.sum(outs == -1))
        n_fail_p2 = int(np.sum(outs == -2))
        n_pend = int(np.sum(outs == 0))
        n_p1 = int(np.sum((outs == 1) | (outs == -2)))
        full_r = n_pass / n_dec * 100.0
        p2_c = n_pass / n_p1 * 100.0
        pass_per_mo = (n_dec / 141.0) * (full_r / 100.0)
        print(
            f"  {lbl:27s} | Full={full_r:5.1f}% ({n_pass}/{n_dec}, P1f={n_fail_p1}, P2f={n_fail_p2}, Open={n_pend}) | P1={n_p1/n_dec*100:5.1f}% | KeepP2|P1={p2_c:5.1f}% | "
            f"Med={int(np.median(dtot[outs==1])):3d}d (P1={int(np.median(dp1[outs==1])):2d}+P2={int(np.median(dp2[outs==1])):2d}) Mean={np.mean(dtot[outs==1]):5.1f}d | "
            f"Pass/Mo={pass_per_mo:4.1f} | Cost=${499.0/(full_r/100.0):5,.0f}"
        )

    bdays_full = pd.date_range(df['exit_date'].min(), df['exit_date'].max(), freq='B')
    t_day_idx = np.clip(
        np.searchsorted(bdays_full.to_numpy(dtype='datetime64[D]'), df['exit_date'].to_numpy(dtype='datetime64[D]')),
        0, len(bdays_full) - 1,
    )
    n_bd = len(bdays_full)
    d_start = np.searchsorted(t_day_idx, np.arange(n_bd), side='left').astype(np.int32)
    d_end = np.searchsorted(t_day_idx, np.arange(n_bd), side='right').astype(np.int32)

    print("\n2. 5,000-PATH TRADE-EXACT MONTE CARLO (`11.83-Yr` FundedNext Lifecycle, `21d/14d` Rule):")
    for idx, (lbl, m1, m2, mf) in enumerate([
        ("V1: 2.5/2.0 -> 1.00x",       2.5,  2.0, 1.00),
        ("V2a: 3.0/2.0 -> 1.25x",      3.0,  2.0, 1.25),
        ("V2b-Zero: 2.0/2.0 -> 1.50x", 2.0,  2.0, 1.50),
        ("V2b-Safe: 2.25/2.0->1.50x",  2.25, 2.0, 1.50),
        ("V2b-Ref: 3.0/2.5 -> 1.50x",  3.0,  2.5, 1.50),
        ("V2c: 3.5/2.5 -> 1.75x",      3.5,  2.5, 1.75),
        ("V2d: 3.5/2.5 -> 2.00x",      3.5,  2.5, 2.00),
    ]):
        nets, chks, bf, be, fp = _sim_trade_mc_lifecycle_nb(base_ret, d_start, d_end, n_bd, 142, m1, m2, mf, 5000, 700 + idx)
        p5, p50, p95 = np.percentile(nets, [5, 50, 95])
        mn = np.mean(nets)
        print(
            f"  {lbl:25s} | MEAN=${mn:8,.0f} (${mn*3/142:,.0f}/mo @300k) | MED=${p50:8,.0f} | "
            f"P5..P95=${p5:7,.0f}..${p95:8,.0f} | Resets={np.mean(bf+be):.2f} | Funded={np.mean(fp):.1f}%"
        )

    td_to_cal = 365.25 / 252.0
    print("\n2B. 10,000-PATH TRADE-EXACT MONTE CARLO ($100k PERSONAL COMPOUNDING ACCOUNT):")
    for m_lbl, mult in [("Base 1.0x", 1.0), ("Mild Risky 1.5x", 1.5)]:
        for h_lbl, n_blk in [("1-Yr  (12 blk)", 12), ("5-Yr  (60 blk)", 60), ("11.83-Yr (142 blk)", 142)]:
            eq, mdd, cagr = _sim_personal_mc_nb(base_ret, d_start, d_end, n_bd, n_blk, mult, 10000, int(800 + mult * 10 + n_blk))
            eq_q = np.percentile(eq, [5, 25, 50, 75, 95])
            dd_q = np.percentile(mdd, [5, 50, 95])
            cg_q = np.percentile(cagr, [5, 50, 95])
            print(
                f"  {m_lbl:16s} | {h_lbl:18s} | Eq Med=${eq_q[2]:10,.0f} (P5=${eq_q[0]:9,.0f}, P25=${eq_q[1]:9,.0f}, "
                f"P75=${eq_q[3]:10,.0f}, P95=${eq_q[4]:10,.0f}) | CAGR Med={cg_q[1]:5.2f}% (P5..P95 {cg_q[0]:4.1f}%..{cg_q[2]:4.1f}%) | "
                f"MaxDD Med={dd_q[1]:6.2f}% (P95Tail={dd_q[0]:6.2f}%)"
            )

    _print_eval_time_mc(
        "3A. BASE RISK (1.0x P1 / 1.0x P2) EVAL PASS-TIME MONTE CARLO (`10,000` Trade-Exact Paths):",
        base_ret, d_start, d_end, n_bd, 1.0, 1.0, td_to_cal, 900
    )
    tot_cal, retry_cal = _print_eval_time_mc(
        "3B. DEDICATED FINAL V2b-FloatSafe (2.25x P1 / 2.0x P2) EVAL PASS-TIME MONTE CARLO (`10,000` Trade-Exact Paths):",
        base_ret, d_start, d_end, n_bd, 2.25, 2.0, td_to_cal, 901
    )

    print("\n4. DEDICATED V2b-FloatSafe (2.25x P1 / 2.0x P2 -> 1.50x Funded) PAYOUTS & FEES MC (`5,000` Paths Across Horizons):")
    horizon_specs = [
        ("1-Yr  (12 blk)", 12),
        ("2-Yr  (24 blk)", 24),
        ("5-Yr  (60 blk)", 60),
        ("11.83-Yr (142 blk)", 142),
    ]
    horizon_results = {}
    for idx, (h_lbl, n_blk) in enumerate(horizon_specs):
        nets, gross, fees_arr, chks, bf, be, fp, fpay_td, all_chk = _sim_v2b_horizon_mc_nb(
            base_ret, d_start, d_end, n_bd, n_blk, 2.25, 2.0, 1.50, 5000, 950 + idx
        )
        resets = bf + be
        net_q = np.percentile(nets, [10, 25, 50, 75, 90])
        grs_q = np.percentile(gross, [10, 25, 50, 75, 90])
        fee_q = np.percentile(fees_arr, [10, 25, 50, 75, 90])
        chk_q = np.percentile(chks, [10, 25, 50, 75, 90])
        rset_q = np.percentile(resets, [10, 25, 50, 75, 90])
        chk_sz_q = np.percentile(all_chk, [10, 25, 50, 75, 90]) if len(all_chk) > 0 else np.zeros(5)
        fpay_cal = fpay_td[fpay_td > 0] * td_to_cal
        med_fpay = float(np.median(fpay_cal)) if len(fpay_cal) > 0 else float('nan')
        print(
            f"  {h_lbl:18s} | Checks Med={chk_q[2]:4.0f} (P25={chk_q[1]:.0f}..P75={chk_q[3]:.0f}, Mean={np.mean(chks):.1f}) | "
            f"SingleChk Med=${chk_sz_q[2]:,.0f} (Mean=${np.mean(all_chk):,.0f}, P25..P75=${chk_sz_q[1]:,.0f}..${chk_sz_q[3]:,.0f})"
        )
        print(
            f"    -> $100k: Gross Med=${grs_q[2]:8,.0f} | Fees Med=${fee_q[2]:5,.0f} (Mean=${np.mean(fees_arr):5,.0f}, "
            f"P25..P75=${fee_q[1]:,.0f}..${fee_q[3]:,.0f}) | Net Med=${net_q[2]:8,.0f} (Mean=${np.mean(nets):8,.0f}, "
            f"P10..P90=${net_q[0]:7,.0f}..${net_q[4]:8,.0f})"
        )
        print(
            f"    -> $300k: Gross Med=${grs_q[2]*3:9,.0f} | Fees Med=${fee_q[2]*3:6,.0f} | "
            f"Net Med=${net_q[2]*3:9,.0f} (${net_q[2]*3/n_blk:,.0f}/mo) | Mean=${np.mean(nets)*3:9,.0f} (${np.mean(nets)*3/n_blk:,.0f}/mo) | "
            f"1stPay Med={med_fpay:.0f}d | P(Net>0)={np.mean(nets>0)*100:.1f}% | Resets Med={rset_q[2]:.0f} (Mean={np.mean(resets):.2f})"
        )
        horizon_results[h_lbl] = {
            'n_blk': n_blk, 'nets': nets, 'gross': gross, 'fees': fees_arr,
            'chks': chks, 'resets': resets, 'all_chk': all_chk,
        }

    # Generate visual artifact summarizing Final V2b Monte Carlo
    art_dir = os.path.join(repo_dir, 'artifacts')
    os.makedirs(art_dir, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(14.5, 9.5), facecolor='#0f172a')
    for ax in axes.flat:
        ax.set_facecolor('#1e293b')
        ax.tick_params(colors='#e2e8f0', labelsize=9.5)
        for sp in ax.spines.values():
            sp.set_color('#475569')

    # Panel 1: Eval Days Distribution (Clean Single-Try vs Retry-Until-Funded #1)
    ax1 = axes[0, 0]
    bins1 = np.arange(0, min(420, int(np.percentile(retry_cal, 97)) + 15), 14)
    ax1.hist(tot_cal, bins=bins1, density=True, alpha=0.72, color='#38bdf8', label=f'Clean Pass (Med {np.median(tot_cal):.0f}d)')
    ax1.hist(retry_cal, bins=bins1, density=True, alpha=0.50, color='#f59e0b', label=f'Until Funded #1 w/ Retries (Med {np.median(retry_cal):.0f}d)')
    ax1.axvline(np.median(tot_cal), color='#38bdf8', lw=2, ls='--')
    ax1.axvline(np.median(retry_cal), color='#f59e0b', lw=2, ls='--')
    ax1.set_title('V2b-FloatSafe (2.25x P1 / 2.0x P2) Eval Time to Pass (10,000 MC Paths)', color='#f8fafc', fontweight='bold', fontsize=11)
    ax1.set_xlabel('Calendar Days from Start', color='#cbd5e1')
    ax1.set_ylabel('Probability Density', color='#cbd5e1')
    ax1.legend(facecolor='#0f172a', edgecolor='#475569', labelcolor='#f8fafc', fontsize=8.8)
    ax1.grid(alpha=0.18, color='#94a3b8')

    # Panel 2: Payout Checks Count Across Horizons
    ax2 = axes[0, 1]
    labels_h = ['1-Yr\n(12m)', '2-Yr\n(24m)', '5-Yr\n(60m)', '11.83-Yr\n(142m)']
    chk_data = [horizon_results[k]['chks'] for k, _ in horizon_specs]
    bp = ax2.boxplot(chk_data, patch_artist=True, showfliers=False, medianprops=dict(color='#f8fafc', lw=2))
    for patch, col in zip(bp['boxes'], ['#38bdf8', '#22c55e', '#a855f7', '#f59e0b']):
        patch.set_facecolor(col)
        patch.set_alpha(0.75)
    for w in bp['whiskers'] + bp['caps']:
        w.set_color('#cbd5e1')
    ax2.set_xticklabels(labels_h)
    for i, arr in enumerate(chk_data, 1):
        ax2.text(i, np.median(arr) + 1.5, f'Med: {int(np.median(arr))}', ha='center', color='#f8fafc', fontsize=9, fontweight='bold')
    ax2.set_title('V2b Payout Checks Received Across Horizons (5,000 MC Paths)', color='#f8fafc', fontweight='bold', fontsize=11)
    ax2.set_ylabel('Total Payout Checks Received', color='#cbd5e1')
    ax2.grid(axis='y', alpha=0.18, color='#94a3b8')

    # Panel 3: Net Payout vs Fees Paid ($300k 3-Account Allocation)
    ax3 = axes[1, 0]
    x = np.arange(len(horizon_specs))
    med_net_300 = [np.median(horizon_results[k]['nets']) * 3 / 1000.0 for k, _ in horizon_specs]
    med_fee_300 = [np.median(horizon_results[k]['fees']) * 3 / 1000.0 for k, _ in horizon_specs]
    p10_net_300 = [np.percentile(horizon_results[k]['nets'], 10) * 3 / 1000.0 for k, _ in horizon_specs]
    p90_net_300 = [np.percentile(horizon_results[k]['nets'], 90) * 3 / 1000.0 for k, _ in horizon_specs]
    yerr_low = [max(0.0, m - l) for m, l in zip(med_net_300, p10_net_300)]
    yerr_hi = [max(0.0, h - m) for m, h in zip(med_net_300, p90_net_300)]
    w = 0.38
    b1 = ax3.bar(x - w / 2, med_net_300, width=w, yerr=[yerr_low, yerr_hi], capsize=4,
                 color='#22c55e', ecolor='#cbd5e1', alpha=0.85, label='Median Net Cash (P10-P90)')
    b2 = ax3.bar(x + w / 2, med_fee_300, width=w, color='#ef4444', alpha=0.85, label='Median Total Fees Paid')
    for i, (mn, mf) in enumerate(zip(med_net_300, med_fee_300)):
        ax3.text(i - w / 2, mn + 12, f'USD {mn:,.0f}k', ha='center', color='#bbf7d0', fontsize=8.5, fontweight='bold')
        ax3.text(i + w / 2, mf + 8, f'USD {mf:.1f}k', ha='center', color='#fecaca', fontsize=8.5, fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(labels_h)
    ax3.set_title('USD 300k Account: Median Net Cash vs Fees Paid (USD Thousands)', color='#f8fafc', fontweight='bold', fontsize=11)
    ax3.set_ylabel('USD Thousands (3 x USD 100k Accounts)', color='#cbd5e1')
    ax3.legend(facecolor='#0f172a', edgecolor='#475569', labelcolor='#f8fafc', fontsize=8.8)
    ax3.grid(axis='y', alpha=0.18, color='#94a3b8')

    # Panel 4: Single Payout Check Size Distribution (11.83-Yr V2b)
    ax4 = axes[1, 1]
    full_chks = horizon_results["11.83-Yr (142 blk)"]['all_chk']
    clipped_chks = np.clip(full_chks, 1500, 6500)
    ax4.hist(clipped_chks, bins=36, color='#a855f7', alpha=0.82, edgecolor='#0f172a')
    med_c = float(np.median(full_chks))
    mean_c = float(np.mean(full_chks))
    ax4.axvline(med_c, color='#f8fafc', lw=2, ls='--', label=f'Median Check: USD {med_c:,.0f}')
    ax4.axvline(mean_c, color='#f59e0b', lw=2, ls=':', label=f'Mean Check: USD {mean_c:,.0f}')
    ax4.set_title('V2b Single Payout Check Size Distribution (per USD 100k Account)', color='#f8fafc', fontweight='bold', fontsize=11)
    ax4.set_xlabel('Net 80% Check Received (USD, capped at 6.5k bin)', color='#cbd5e1')
    ax4.set_ylabel('Check Count Across 5,000 Paths', color='#cbd5e1')
    ax4.legend(facecolor='#0f172a', edgecolor='#475569', labelcolor='#f8fafc', fontsize=8.8)
    ax4.grid(alpha=0.18, color='#94a3b8')

    fig.suptitle(
        'FINAL CHOSEN BLUEPRINT (10-ENGINE): V2b-FloatSafe (2.25x P1 -> 2.0x P2 -> 1.50x Funded) Monte Carlo',
        color='#f8fafc', fontweight='bold', fontsize=13.5, y=0.98
    )
    plt.tight_layout(rect=[0, 0, 1, 0.955])
    chart_out = os.path.join(art_dir, 'v2b_final_blueprint_monte_carlo.png')
    fig.savefig(chart_out, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"\nSaved Monte Carlo chart: {chart_out}")

    print("\n5. CLOSED-TRADE REFERENCE V2b (3.0x P1 / 2.5x P2 -> 1.50x Funded) MC SUMMARY:")
    fs_out, fs_p1, fs_p2, fs_tot, fr_tot, fr_att = _sim_v2b_eval_time_mc_nb(base_ret, d_start, d_end, n_bd, 3.0, 2.5, 10000, 991)
    pm = fs_out == 1; p1m = (fs_out == 1) | (fs_out == -2)
    print(
        f"  Eval Time (10k MC): Full={np.mean(pm)*100:.1f}% (P1={np.mean(p1m)*100:.1f}%, P2|P1={np.sum(pm)/np.sum(p1m)*100:.1f}%) | "
        f"Clean Med={np.median(fs_tot[pm]*td_to_cal):.1f}d (P1={np.median(fs_p1[p1m]*td_to_cal):.1f}d + P2={np.median(fs_p2[pm]*td_to_cal):.1f}d) | "
        f"Until Funded #1 Med={np.median(fr_tot[fr_tot>0]*td_to_cal):.1f}d (Mean={np.mean(fr_tot[fr_tot>0]*td_to_cal):.1f}d, Fees Med=${np.median(fr_att[fr_tot>0]*499):,.0f}, Mean=${np.mean(fr_att[fr_tot>0]*499):,.0f})"
    )
    nets_s, grs_s, fee_s, chk_s, bf_s, be_s, fp_s, fpay_s, a_chk_s = _sim_v2b_horizon_mc_nb(
        base_ret, d_start, d_end, n_bd, 142, 3.0, 2.5, 1.50, 5000, 992
    )
    print(
        f"  11.83-Yr Lifecycle (5k MC): Checks Med={int(np.median(chk_s))} (SingleChk Med=${np.median(a_chk_s):,.0f}) | "
        f"$100k Net Med=${np.median(nets_s):,.0f} (Mean=${np.mean(nets_s):,.0f}) | "
        f"$300k Net Med=${np.median(nets_s)*3:,.0f} (${np.median(nets_s)*3/142:,.0f}/mo, Mean=${np.mean(nets_s)*3/142:,.0f}/mo) | "
        f"Fees Med=${np.median(fee_s):,.0f} ($300k ${np.median(fee_s)*3:,.0f}) | Funded={np.mean(fp_s):.1f}%"
    )


if __name__ == '__main__':
    main()
