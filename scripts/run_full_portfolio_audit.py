import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_quint_portfolio_trades_2015_2026.parquet')

    print(f"Loading Master Quint Portfolio dataset from {data_path}...")
    df_trades = pd.read_parquet(data_path)
    n_years = df_trades['year'].nunique()
    print(f"Loaded {len(df_trades):,} audited trades across {df_trades['year'].min()}-{df_trades['year'].max()}.")

    sim = PortfolioSimulator(df_trades, start_capital=100000.0)

    print("\n" + "=" * 80)
    print("1. PERSONAL ACCOUNT COMPOUNDING ($100,000 CAPITAL)")
    print("=" * 80)
    pers = sim.simulate_personal_compounding()
    print(f"Ending Balance:      ${pers['ending_balance']:,.2f}")
    print(f"Net Profit:          ${pers['net_profit']:,.2f} (+{pers['net_profit']/1000:,.1f}%)")
    print(f"{n_years}-Year CAGR:        {pers['cagr']:.2f}% per year")
    print(f"Max Drawdown:        {pers['max_drawdown_pct']:.2f}%")
    print(f"Calmar Ratio:        {pers['calmar_ratio']:.2f}")
    print(f"Daily Sharpe Ratio:  {pers['daily_sharpe']:.2f}")
    print(f"Daily Sortino Ratio: {pers['daily_sortino']:.2f}")

    print("\n" + "=" * 80)
    print("2. PROP FIRM FUNDED ACCOUNT PAYOUT LEDGER ($100k ACCOUNT | 80% SPLIT)")
    print("=" * 80)
    prop = sim.simulate_prop_firm_payouts()
    print(f"Total Cash Wired:    ${prop['total_cash_wired']:,.2f}")
    print(f"Total Payout Checks: {prop['total_checks']} checks")
    print(f"Blown Accounts:      {prop['blown_accounts']} (Min Bal: ${prop['min_balance']:,.2f})")
    print(f"Average Check Size:  ${prop['avg_check_size']:,.2f}")
    print(f"Annual Cash Average: ${prop['total_cash_wired']/n_years:,.2f} / year")
    print(f"At $300k Allocation: ${prop['total_cash_wired']*3:,.2f} (~${prop['total_cash_wired']*3/n_years:,.2f} / year)")

    print("\nYearly Payouts:")
    for y in sorted(prop['yearly_checks'].keys()):
        print(
            f"  {y}: {prop['yearly_checks'][y]:2d} checks | "
            f"$100k: ${prop['yearly_cash'][y]:9,.2f} | "
            f"$300k: ${prop['yearly_cash'][y]*3:10,.2f}"
        )


if __name__ == '__main__':
    main()
