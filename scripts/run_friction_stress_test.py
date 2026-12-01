import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_trio_core_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    sim = PortfolioSimulator(df, start_capital=100000.0)

    results = []
    for f_r in [0.00, 0.02, 0.04, 0.06, 0.08]:
        pers = sim.simulate_personal_compounding(friction_r=f_r)
        prop = sim.simulate_prop_firm_payouts(friction_r=f_r)
        results.append({
            'Friction_R': f'{f_r:.2f} R',
            'Extra_Cost': f'${f_r*240:.2f}/tr',
            'Personal_Final': f"${pers['ending_balance']:,.0f}",
            'CAGR': f"{pers['cagr']:.2f}%",
            'Max_DD': f"{pers['max_drawdown_pct']:.2f}%",
            'Prop_Net_Wired': f"${prop['net_cash_after_fees']:,.0f}",
            'Checks': prop['total_checks'],
            'Blown': prop['blown_accounts'],
        })

    print("\n" + "=" * 95)
    print(f"INSTITUTIONAL FRICTION SENSITIVITY AUDIT ({len(df):,} TRADES, 2015-2026, STRICT RESET + RE-PASS)")
    print("=" * 95)
    print(pd.DataFrame(results).to_string(index=False))


if __name__ == '__main__':
    main()
