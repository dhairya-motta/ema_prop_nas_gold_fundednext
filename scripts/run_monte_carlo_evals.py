import os, sys
import pandas as pd
import numpy as np

def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quad_portfolio_trades_2015_2024.parquet')
    df = pd.read_parquet(data_path)
    
    n_trades = len(df)
    total_cal_days = (df['entry_dt'].max() - df['entry_dt'].min()).days
    avg_trades_day = n_trades / total_cal_days # ~1.97 trades/calendar day
    
    print(f"Running 1,000-run Monte Carlo Simulation on Evaluation Pass Times...")
    
    def simulate_eval(risk_mult=1.0, name="Baseline"):
        w_r = (df['r_mult'] * df['risk_weight'] * risk_mult).values
        n_pool = len(w_r)
        
        passed = 0; failed = 0; days_list = []
        for _ in range(1000):
            # Phase 1: 8% target, 10% max DD
            perm1 = np.random.choice(n_pool, size=2000, replace=True)
            b = 100000.0; pk = b; p1_trades = 0; p1_p = False; p1_b = False
            for wr in perm1:
                b += b * wr
                p1_trades += 1
                if b > pk: pk = b
                if (pk - b) / 100000.0 >= 0.10: p1_b = True; break
                if (b - 100000.0) / 100000.0 >= 0.08: p1_p = True; break
            if not p1_p or p1_b: failed += 1; continue
            
            # Phase 2: 5% target, 10% max DD
            perm2 = np.random.choice(n_pool, size=2000, replace=True)
            b2 = 100000.0; pk2 = b2; p2_trades = 0; p2_p = False; p2_b = False
            for wr in perm2:
                b2 += b2 * wr
                p2_trades += 1
                if b2 > pk2: pk2 = b2
                if (pk2 - b2) / 100000.0 >= 0.10: p2_b = True; break
                if (b2 - 100000.0) / 100000.0 >= 0.05: p2_p = True; break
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
