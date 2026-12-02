import os
import pandas as pd


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_6engine_portfolio_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)
    df = df.sort_values('exit_dt').reset_index(drop=True)
    df['ym'] = df['exit_dt'].dt.to_period('M')
    yrs_span = max((df['exit_dt'].max() - df['exit_dt'].min()).days / 365.25, 1.0)
    engines = sorted(df['engine'].unique())

    def simulate_stepping(mode='static'):
        b = 100000.0
        pk = b
        max_dd = 0.0
        curr_ym = None
        engine_month_r = {e: 0.0 for e in engines}

        for _, row in df.iterrows():
            eng = row['engine']
            r = row['r_mult']
            ym = row['ym']
            rk = row['risk_weight']

            if ym != curr_ym:
                curr_ym = ym
                engine_month_r = {e: 0.0 for e in engines}

            mr = engine_month_r[eng]
            if mode == 'pyramiding':
                if mr >= 2.0:
                    rk *= 1.5
            elif mode == 'two_way':
                if mr >= 2.0:
                    rk *= 1.5
                elif mr <= -2.0:
                    rk *= 0.5

            b += b * (rk * r)
            if b > pk:
                pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd:
                max_dd = d
            engine_month_r[eng] += r

        cagr = ((b / 100000.0) ** (1.0 / yrs_span) - 1.0) * 100.0
        calmar = cagr / max_dd if max_dd > 0 else 0.0
        print(f"  {mode:12s} | End=${b:10,.2f} | CAGR={cagr:5.2f}% | MaxDD={max_dd:5.2f}% | Calmar={calmar:4.2f}")

    print(f"Stepping Risk Audit on 6-Engine Config E + JPX 30m ({len(df):,} trades, {yrs_span:.2f} yrs):")
    for m in ['static', 'pyramiding', 'two_way']:
        simulate_stepping(m)


if __name__ == '__main__':
    main()
