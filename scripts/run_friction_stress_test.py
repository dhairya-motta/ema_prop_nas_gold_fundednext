import os
import pandas as pd


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_trio_core_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
    df = df.sort_values('entry_dt').reset_index(drop=True)
    yrs_span = max((df['entry_dt'].max() - df['entry_dt'].min()).days / 365.25, 1.0)

    def test_friction(f_r):
        b = 100000.0
        pk = b
        max_dd = 0.0
        fb = 100000.0
        cash = 0.0
        checks = 0
        blown = 0
        for _, row in df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - f_r
            b += b * (rk * r)
            if b > pk:
                pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd:
                max_dd = d

            fb += 100000.0 * (rk * r)
            if fb <= 90000.0:
                blown += 1
                fb = 100000.0
            if fb >= 102000.0:
                cash += (fb - 100000.0) * 0.80
                checks += 1
                fb = 100000.0

        cagr = ((b / 100000.0) ** (1.0 / yrs_span) - 1.0) * 100.0
        return {
            'Friction_R': f'{f_r:.2f} R',
            'Extra_Cost': f'${f_r*240:.2f}/tr',
            'Personal_Final': f'${b:,.0f}',
            'CAGR': f'{cagr:.2f}%',
            'Max_DD': f'{max_dd:.2f}%',
            'Cash_Wired': f'${cash:,.0f}',
            'Checks': checks,
            'Blown': blown,
        }

    results = [
        test_friction(0.00),
        test_friction(0.02),
        test_friction(0.04),
        test_friction(0.06),
        test_friction(0.08),
    ]
    print("\n" + "=" * 95)
    print(f"INSTITUTIONAL FRICTION SENSITIVITY AUDIT (ALL {len(df):,} TRADES, 2015-{df['year'].max()})")
    print("=" * 95)
    print(pd.DataFrame(results).to_string(index=False))


if __name__ == '__main__':
    main()
