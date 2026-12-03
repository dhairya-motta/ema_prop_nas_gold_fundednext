import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_10engine_portfolio_trades_2015_2026.parquet')

    print(f"Loading 10-Engine Portfolio (`Config E + Multi-Asset Mean Reversion`) dataset from {data_path}...")
    df_trades = pd.read_parquet(data_path)
    df_trades['exit_dt'] = pd.to_datetime(df_trades['exit_dt']).dt.tz_localize(None)
    print(f"Loaded {len(df_trades):,} audited trades across {df_trades['exit_dt'].min().date()} to {df_trades['exit_dt'].max().date()}.")

    sim = PortfolioSimulator(df_trades, start_capital=100000.0)
    yrs = sim.years_span

    print("\n" + "=" * 96)
    print("1. PERSONAL $100,000 ACCOUNT COMPOUNDING ACROSS RISK TIERS (`2015–Nov 2026`, `exit_dt` ORDERED)")
    print("=" * 96)
    for lbl, mult in [
        ("1.0x Base (0.35% / 0.15%)",          1.0),
        ("1.5x Mild (0.525% / 0.225%)",        1.5),
        ("2.0x Little Aggr (0.70% / 0.30%)",   2.0),
        ("3.0x Aggressive (1.05% / 0.45%)",    3.0),
        ("4.0x Super Aggr (1.40% / 0.60%)",    4.0),
    ]:
        p = sim.simulate_personal_compounding(risk_mult=mult)
        print(
            f"  {lbl:34s} | End=${p['ending_balance']:11,.0f} | CAGR={p['cagr']:5.2f}% | "
            f"MaxDD={p['max_drawdown_pct']:5.2f}% | Calmar={p['calmar_ratio']:4.2f} | "
            f"Sharpe={p['daily_sharpe']:4.2f} | Sortino={p['daily_sortino']:4.2f}"
        )

    print("\n" + "=" * 96)
    print("2. FUNDEDNEXT STATIC ($100k | 80% SPLIT | 21d FIRST / 14d CYCLE | START IN P1 DAY 1)")
    print("=" * 96)
    versions = [
        ("V1: Safe Max-Safety   (2.5/2.0 -> 1.00x)", 2.5, 2.0, 1.00),
        ("V2a: Mild Plus        (3.0/2.0 -> 1.25x)", 3.0, 2.0, 1.25),
        ("V2b-Zero: Zero-Fail   (2.0/2.0 -> 1.50x)", 2.0, 2.0, 1.50),
        ("V2b-Safe: Float-Safe* (2.25/2.0 -> 1.50x)", 2.25, 2.0, 1.50),
        ("V2b: Closed Ref       (3.0/2.5 -> 1.50x)", 3.0, 2.5, 1.50),
        ("V2c: Med Aggr         (3.5/2.5 -> 1.75x)", 3.5, 2.5, 1.75),
        ("V2d: Full 2x Funded   (3.5/2.5 -> 2.00x)", 3.5, 2.5, 2.00),
        ("V2e: High 2.5x Fund   (4.0/2.5 -> 2.50x)", 4.0, 2.5, 2.50),
        ("V2f: Ultra 3x Fund    (4.0/3.0 -> 3.00x)", 4.0, 3.0, 3.00),
    ]
    for lbl, m1, m2, mf in versions:
        pr = sim.simulate_prop_firm_payouts(
            first_payout_days=21, payout_cycle_days=14,
            p1_mult=m1, p2_mult=m2, funded_mult=mf, start_in_p1=True
        )
        mo100 = pr['net_cash_after_fees'] / (yrs * 12.0)
        print(
            f"  {lbl:41s} | Net=${pr['net_cash_after_fees']:8,.0f} "
            f"(${mo100:,.0f}/mo | $300k: ${mo100*3:,.0f}/mo) | "
            f"Chks={pr['total_checks']:3d} (Avg ${pr['avg_check_size']:,.0f}) | "
            f"Blown(Fd/Ev)={pr['blown_accounts']}/{pr['failed_evals']} | FundedTime={pr['funded_pct']:4.1f}%"
        )


if __name__ == '__main__':
    main()
