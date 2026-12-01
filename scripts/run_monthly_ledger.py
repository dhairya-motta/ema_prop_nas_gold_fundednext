import os
import pandas as pd


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_trio_core_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)
    df = df.sort_values('exit_dt').reset_index(drop=True)
    df['pnl_100k'] = 100000.0 * df['risk_weight'] * df['r_mult']
    df['ym'] = df['exit_dt'].dt.to_period('M')

    all_months = pd.period_range('2015-01', '2026-10', freq='M')
    phase = 'FUNDED'
    pf_bal = 100000.0
    blown = 0
    fees = 0.0
    rows = []

    for ym in all_months:
        sub = df[df['ym'] == ym]
        mo_pnl = sub['pnl_100k'].sum()
        mo_ret_pct = mo_pnl / 100000.0 * 100.0

        cur_mo = 0.0
        pk_mo = 0.0
        intra_dd = 0.0
        checks = 0
        wired = 0.0
        min_pf_bal_mo = pf_bal if phase == 'FUNDED' else 100000.0

        for _, t in sub.iterrows():
            p = t['pnl_100k']
            cur_mo += p
            if cur_mo > pk_mo:
                pk_mo = cur_mo
            intra_dd = max(intra_dd, (pk_mo - cur_mo) / 100000.0 * 100.0)

            pf_bal += p
            if phase == 'FUNDED':
                min_pf_bal_mo = min(min_pf_bal_mo, pf_bal)

            if pf_bal <= 90000.0:
                blown += 1
                fees += 499.0
                phase = 'P1'
                pf_bal = 100000.0
                continue

            if phase == 'P1' and pf_bal >= 108000.0:
                phase = 'P2'
                pf_bal = 100000.0
            elif phase == 'P2' and pf_bal >= 105000.0:
                phase = 'FUNDED'
                pf_bal = 100000.0
            elif phase == 'FUNDED' and pf_bal >= 102000.0:
                w = (pf_bal - 100000.0) * 0.80
                wired += w
                checks += 1
                pf_bal = 100000.0

        rows.append({
            'ym': str(ym),
            'year': ym.year,
            'month': ym.month,
            'trades': len(sub),
            'ret_pct': mo_ret_pct,
            'intra_dd_pct': intra_dd,
            'min_pf_bal': min_pf_bal_mo,
            'phase_end': phase,
            'checks': checks,
            'wired_100k': wired,
        })

    df_m = pd.DataFrame(rows)
    print(f"Months: {len(df_m)} | Win Months: {(df_m['ret_pct']>0).sum()} ({(df_m['ret_pct']>0).mean()*100:.1f}%)")
    print(f"Monthly Ret -> Mean: {df_m['ret_pct'].mean():+.2f}% | Best: {df_m['ret_pct'].max():+.2f}% | Worst: {df_m['ret_pct'].min():+.2f}%")
    print(f"Intra-Mo DD -> Mean: -{df_m['intra_dd_pct'].mean():.2f}% | Worst: -{df_m['intra_dd_pct'].max():.2f}%")
    print(f"Blown Accounts: {blown} (Fees: ${fees:,.0f}) | Total Checks: {df_m['checks'].sum()} | Gross Wired: ${df_m['wired_100k'].sum():,.2f} | Net After Fee: ${df_m['wired_100k'].sum()-fees:,.2f}")


if __name__ == '__main__':
    main()
