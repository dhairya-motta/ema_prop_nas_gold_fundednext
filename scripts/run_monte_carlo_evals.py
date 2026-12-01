import os
import pandas as pd
import numpy as np


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quint_portfolio_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
    df = df.sort_values('entry_dt').reset_index(drop=True)

    # Calculate active-years calendar density from full 5-engine 2015-2024 period
    df_full = df[df['year'] <= 2024]
    total_cal_days = max((df_full['entry_dt'].max() - df_full['entry_dt'].min()).days, 1)
    avg_trades_day = len(df_full) / total_cal_days

    print(f"Running 1,000-run Monte Carlo Simulation on Evaluation Pass Times ({len(df):,} trades)...")

    def simulate_eval(risk_mult=1.0, name="Baseline"):
        np.random.seed(42)
        w_r = (df['r_mult'] * df['risk_weight'] * risk_mult).values
        n_pool = len(w_r)

        passed = 0
        failed = 0
        days_list = []
        for _ in range(1000):
            # Phase 1: 8% target, 10% max DD
            perm1 = np.random.choice(w_r, size=2500, replace=True)
            b = 100000.0
            pk = b
            p1_trades = 0
            p1_p = False
            p1_b = False
            for wr in perm1:
                b += b * wr
                p1_trades += 1
                if b > pk:
                    pk = b
                if (pk - b) / 100000.0 >= 0.10:
                    p1_b = True
                    break
                if (b - 100000.0) / 100000.0 >= 0.08:
                    p1_p = True
                    break
            if not p1_p or p1_b:
                failed += 1
                continue

            # Phase 2: 5% target, 10% max DD
            perm2 = np.random.choice(w_r, size=2500, replace=True)
            b2 = 100000.0
            pk2 = b2
            p2_trades = 0
            p2_p = False
            p2_b = False
            for wr in perm2:
                b2 += b2 * wr
                p2_trades += 1
                if b2 > pk2:
                    pk2 = b2
                if (pk2 - b2) / 100000.0 >= 0.10:
                    p2_b = True
                    break
                if (b2 - 100000.0) / 100000.0 >= 0.05:
                    p2_p = True
                    break
            if p2_p and not p2_b:
                passed += 1
                days_list.append((p1_trades + p2_trades) / avg_trades_day)
            else:
                failed += 1

        pr = passed / (passed + failed) * 100.0
        print(f"\n--- {name} (1,000 Runs) ---")
        print(f"Pass Rate:   {pr:.1f}%")
        print(f"Median Days: {np.median(days_list):.0f} calendar days (~{np.median(days_list)/30:.1f} months)")
        print(f"Fastest 10%: {np.percentile(days_list, 10):.0f} calendar days (~{np.percentile(days_list, 10)/30:.1f} months)")
        print(f"90th Pct:    {np.percentile(days_list, 90):.0f} calendar days (~{np.percentile(days_list, 90)/30:.1f} months)")

    simulate_eval(1.0, "Baseline (1.0x Institutional Risk)")
    simulate_eval(1.5, "Sprint Mode (1.5x Evaluation Risk)")
    simulate_eval(2.0, "Hyper Sprint (2.0x Evaluation Risk)")


if __name__ == '__main__':
    main()
