import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_trio_core_trades_2015_2026.parquet')

    print(f"Loading Clean 3-Engine Core dataset from {data_path}...")
    df_trades = pd.read_parquet(data_path)
    df_trades['exit_dt'] = pd.to_datetime(df_trades['exit_dt']).dt.tz_localize(None)
    print(f"Loaded {len(df_trades):,} audited trades across {df_trades['exit_dt'].min().date()} to {df_trades['exit_dt'].max().date()}.")

    sim = PortfolioSimulator(df_trades, start_capital=100000.0)
    yrs = sim.years_span

    print("\n" + "=" * 80)
    print("1. PERSONAL ACCOUNT COMPOUNDING ($100,000 CAPITAL | EXIT-DATE ORDERED)")
    print("=" * 80)
    pers = sim.simulate_personal_compounding()
    print(f"Ending Balance:      ${pers['ending_balance']:,.2f}")
    print(f"Net Profit:          ${pers['net_profit']:,.2f} (+{pers['net_profit']/1000:,.1f}%)")
    print(f"Annualized CAGR:     {pers['cagr']:.2f}% per year ({yrs:.2f} yrs)")
    print(f"Max Drawdown:        {pers['max_drawdown_pct']:.2f}%")
    print(f"Calmar Ratio:        {pers['calmar_ratio']:.2f}")
    print(f"Daily Sharpe Ratio:  {pers['daily_sharpe']:.2f}")
    print(f"Daily Sortino Ratio: {pers['daily_sortino']:.2f}")

    print("\n" + "=" * 80)
    print("2. FUNDEDNEXT STATIC PROP LEDGER ($100k | 80% SPLIT | STRICT RESET + RE-PASS)")
    print("=" * 80)
    prop = sim.simulate_prop_firm_payouts()
    print(f"Gross Cash Wired:    ${prop['total_cash_wired']:,.2f}")
    print(f"Reset Fees Paid:     ${prop['total_fees']:,.2f} ({prop['blown_accounts']} blown)")
    print(f"Net Cash After Fees: ${prop['net_cash_after_fees']:,.2f}")
    print(f"Total Payout Checks: {prop['total_checks']} checks (Avg: ${prop['avg_check_size']:,.2f})")
    print(f"Min Funded Balance:  ${prop['min_balance']:,.2f}")
    print(f"Monthly Net Average: ${prop['net_cash_after_fees']/(yrs*12.0):,.2f} / month")
    print(f"At $300k Allocation: ${prop['net_cash_after_fees']*3:,.2f} (~${prop['net_cash_after_fees']*3/(yrs*12.0):,.2f} / month)")

    print("\nYearly Payouts:")
    for y in sorted(prop['yearly_checks'].keys()):
        print(
            f"  {y}: {prop['yearly_checks'][y]:2d} checks | "
            f"$100k: ${prop['yearly_cash'][y]:9,.2f} | "
            f"$300k: ${prop['yearly_cash'][y]*3:10,.2f}"
        )


if __name__ == '__main__':
    main()
