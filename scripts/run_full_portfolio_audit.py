import os, sys
import pandas as pd
import numpy as np

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator

def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quad_portfolio_trades_2015_2024.parquet')
    
    print(f"Loading Master Quad Portfolio dataset from {data_path}...")
    df_trades = pd.read_parquet(data_path)
    print(f"Loaded {len(df_trades):,} audited trades across 2015-2024.")
    
    sim = PortfolioSimulator(df_trades, start_capital=100000.0)
    
    print("\n" + "="*80)
    print("1. PERSONAL ACCOUNT COMPOUNDING ($100,000 CAPITAL)")
    print("="*80)
    pers = sim.simulate_personal_compounding()
    print(f"Ending Balance:      ${pers['ending_balance']:,.2f}")
    print(f"Net Profit:          ${pers['net_profit']:,.2f} (+{pers['net_profit']/1000:,.1f}%)")
    print(f"10-Year CAGR:        {pers['cagr']:.2f}% per year")
    print(f"Max Drawdown:        {pers['max_drawdown_pct']:.2f}%")
    print(f"Calmar Ratio:        {pers['calmar_ratio']:.2f}")
    
    print("\n" + "="*80)
    print("2. PROP FIRM FUNDED ACCOUNT PAYOUT LEDGER ($100k ACCOUNT | 80% SPLIT)")
    print("="*80)
    prop = sim.simulate_prop_firm_payouts()
    print(f"Total Cash Wired:    ${prop['total_cash_wired']:,.2f}")
    print(f"Total Payout Checks: {prop['total_checks']} checks")
    print(f"Average Check Size:  ${prop['avg_check_size']:,.2f}")
    print(f"Annual Cash Average: ${prop['total_cash_wired']/10.0:,.2f} / year")
    print(f"At $300k Allocation: ${prop['total_cash_wired']*3:,.2f} (~${prop['total_cash_wired']*0.30:,.2f} / year)")

if __name__ == '__main__':
    main()
