import os, sys
import pandas as pd
import numpy as np

def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quad_portfolio_trades_2015_2024.parquet')
    df = pd.read_parquet(data_path)
    
    def test_friction(f_r):
        b = 100000.0; pk = b; max_dd = 0.0
        fb = 100000.0; cash = 0.0; checks = 0
        for _, row in df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - f_r
            b += b * (rk * r)
            if b > pk: pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd: max_dd = d
            
            fb += fb * (rk * r)
            if fb >= 102500.0:
                cash += (fb - 100000.0) * 0.80
                checks += 1
                fb = 100000.0
        cagr = ((b / 100000.0) ** (1 / 10.0) - 1.0) * 100.0
        return {
            'Friction_R': f'{f_r:.2f} R',
            'Estimated_Cost': f'${f_r*250:.2f}/tr',
            'Personal_Final': f'${b:,.0f}',
            'CAGR': f'{cagr:.2f}%',
            'Max_DD': f'{max_dd:.2f}%',
            'Cash_Wired': f'${cash:,.0f}',
            'Checks': checks
        }

    results = [test_friction(0.0), test_friction(0.02), test_friction(0.04), test_friction(0.06), test_friction(0.08)]
    print("\n" + "="*85)
    print("INSTITUTIONAL FRICTION SENSITIVITY AUDIT (ALL 7,189 TRADES)")
    print("="*85)
    print(pd.DataFrame(results).to_string(index=False))

if __name__ == '__main__':
    main()
