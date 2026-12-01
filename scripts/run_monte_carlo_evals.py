import os
import numpy as np
import pandas as pd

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


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_5engine_portfolio_trades_2015_2026.parquet')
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
        ("1.0x / 1.0x (Base)",        1.0, 1.0),
        ("2.5x P1 / 2.0x P2 (Safe)",  2.5, 2.0),
        ("3.0x P1 / 2.0x P2 (Sweet)", 3.0, 2.0),
        ("3.0x P1 / 2.5x P2 (V2b)",   3.0, 2.5),
        ("3.5x P1 / 2.5x P2 (V2d)",   3.5, 2.5),
        ("4.0x P1 / 2.5x P2 (Sprint)",4.0, 2.5),
    ]:
        outs, dp1, dp2, dtot = _sim_asym_evals_nb(start_ints, entry_int, day_int, base_ret, m1, m2)
        n_dec = int(np.sum(outs != 0))
        n_pass = int(np.sum(outs == 1))
        n_p1 = int(np.sum((outs == 1) | (outs == -2)))
        full_r = n_pass / n_dec * 100.0
        p2_c = n_pass / n_p1 * 100.0
        print(
            f"  {lbl:27s} | Full={full_r:5.1f}% | P1={n_p1/n_dec*100:5.1f}% | KeepP2|P1={p2_c:5.1f}% | "
            f"MedDays={int(np.median(dtot[outs==1])):3d}d (P1={int(np.median(dp1[outs==1])):2d}+P2={int(np.median(dp2[outs==1])):2d}) | "
            f"Cost=${499.0/(full_r/100.0):5,.0f}"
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
        ("V1: 2.5/2.0 -> 1.00x", 2.5, 2.0, 1.00),
        ("V2a: 3.0/2.0 -> 1.25x", 3.0, 2.0, 1.25),
        ("V2b: 3.0/2.5 -> 1.50x", 3.0, 2.5, 1.50),
        ("V2c: 3.5/2.5 -> 1.75x", 3.5, 2.5, 1.75),
        ("V2d: 3.5/2.5 -> 2.00x", 3.5, 2.5, 2.00),
    ]):
        nets, chks, bf, be, fp = _sim_trade_mc_lifecycle_nb(base_ret, d_start, d_end, n_bd, 142, m1, m2, mf, 5000, 700 + idx)
        p5, p50, p95 = np.percentile(nets, [5, 50, 95])
        mn = np.mean(nets)
        print(
            f"  {lbl:22s} | MEAN=${mn:8,.0f} (${mn*3/142:,.0f}/mo @300k) | MED=${p50:8,.0f} | "
            f"P5..P95=${p5:7,.0f}..${p95:8,.0f} | Resets={np.mean(bf+be):.2f} | Funded={np.mean(fp):.1f}%"
        )


if __name__ == '__main__':
    main()
