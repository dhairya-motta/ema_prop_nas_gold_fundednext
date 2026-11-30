import os, sys
import pandas as pd
import numpy as np

def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quad_portfolio_trades_2015_2024.parquet')
    df = pd.read_parquet(data_path)
    df['ym'] = pd.to_datetime(df['entry_dt']).dt.to_period('M')
    
    def simulate_stepping(mode='static'):
        b = 100000.0; pk = b; max_dd = 0.0
        curr_ym = None
        engine_month_r = {'Fibo London (Variant B)': 0.0, 'Silver Bullet (AM+PM)': 0.0}
        
        for _, row in df.iterrows():
            eng = row['engine']
            r = row['r_mult']
            ym = row['ym']
            rk = row['risk_weight']
            
            if ym != curr_ym:
                curr_ym = ym
                engine_month_r = {'Fibo London (Variant B)': 0.0, 'Silver Bullet (AM+PM)': 0.0}
                
            if eng in engine_month_r:
                mr = engine_month_r[eng]
                if mode == 'pyramiding':
                    if mr >= 2.0: rk *= 1.6
                elif mode == 'two_way':
                    if mr >= 2.0: rk *= 1.5
                    elif mr <= -2.0: rk *= 0.5
                    
            b += b * (rk * r)
            if b > pk: pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd: max_dd = d
            if eng in engine_month_r: engine_month_r[eng] += r
            
        cagr = ((b / 100000.0) ** (1 / 10.0) - 1.0) * 100.0
        calmar = cagr / max_dd if max_dd > 0 else 0
        return {
            'Mode': mode,
            'Final_Balance': f'${b:,.0f}',
            'CAGR': f'{cagr:.2f}%',
            'Max_DD': f'{max_dd:.2f}%',
            'Calmar': f'{calmar:.2f}'
        }

    res = [simulate_stepping('static'), simulate_stepping('two_way'), simulate_stepping('pyramiding')]
    print("\n" + "="*80)
    print("STEPPING RISK METHOD EVALUATION (FIBO & SILVER BULLET)")
    print("="*80)
    print(pd.DataFrame(res).to_string(index=False))

if __name__ == '__main__':
    main()
