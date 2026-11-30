"""
Replicates the 12-Year (2015-2026) Multi-Asset Financial Ledger with FundedNext Pro Scaling
"""
import os, sys
import pandas as pd
import numpy as np

repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(repo_root)

from src.fundednext_pro_scaler import FundedNextProScaler

data_path = os.path.join(repo_root, 'data', 'portfolio_nas_gold_trades_2015_2026.parquet')
if not os.path.exists(data_path):
    print(f"Error: Dataset not found at {data_path}")
    sys.exit(1)

print(f"Loading Master Combined Trade Dataset: {data_path}...")
df_trades = pd.read_parquet(data_path).sort_values('exit_dt').reset_index(drop=True)
print(f"Loaded {len(df_trades):,} trades from {df_trades['exit_dt'].min()} to {df_trades['exit_dt'].max()}")
print("\nAsset Breakdown:")
print(df_trades.groupby('asset').agg(
    Trades=('r_mult', 'count'),
    Total_R=('r_mult', 'sum'),
    WinRate=('r_mult', lambda x: (x > 0).mean() * 100),
    Exp_R=('r_mult', 'mean'),
    PF=('r_mult', lambda x: abs(x[x > 0].sum() / x[x < 0].sum()) if (x < 0).sum() != 0 else 0)
).round(2))

scaler = FundedNextProScaler()

print("\n" + "="*95)
print("RUNNING SIMULATION: FUNDEDNEXT PRO SCALE-UP PROGRAM (2015-2026)")
print("Accounts: 3x $200k Stellar 2-Step ($600,000 Initial Capital)")
print("Risk Setup:")
print("  - NASDAQ: 1.00% Eval | 0.60% / 0.35% / 0.15% Funded")
print("  - GOLD:   1.50% Eval | 1.00% / 0.60% / 0.30% Funded (Asymmetric Boost)")
print("="*95)

df_m, y_sum, ev, accts = scaler.run_simulation(df_trades, wait_for_4pct=True, enable_scaling=True)

print("\n" + "="*95)
print("YEAR-BY-YEAR FINANCIAL LEDGER (NET CASH IN BANK)")
print("="*95)
print(y_sum.to_string())

blown = ev[ev['type'] == 'BLOWN_FUNDED']
scales = ev[ev['type'] == 'SCALE_UP']

print("\n" + "="*95)
print("LIFETIME EXECUTIVE SUMMARY")
print("="*95)
print(f"Total Gross Payouts:    ${df_m['Payouts'].sum():,.2f}")
print(f"Total Challenge Spent:  ${df_m['Spent'].sum():,.2f}")
print(f"Net Cash in Bank:       ${df_m['Cum_Cash'].iloc[-1]:,.2f}")
print(f"Average Monthly Income: ${df_m['Cum_Cash'].iloc[-1] / len(df_m):,.2f} / month")
print(f"Blown Funded Accounts:  {len(blown)}")
print(f"Scaling Events Triggered: {len(scales)}")
if len(scales) > 0:
    for idx, s in scales.drop_duplicates(subset=['dt']).iterrows():
        print(f"  -> Scaled to ${s['new_base']*3/1000:,.1f}k Total Capital on {s['dt'].strftime('%Y-%m-%d')}")
print(f"Final Total Managed Capital: ${accts[0]['base_size']*3:,.2f}")
print(f"Active Profit Split:    {int(accts[0]['split']*100)}%")
print("="*95)
