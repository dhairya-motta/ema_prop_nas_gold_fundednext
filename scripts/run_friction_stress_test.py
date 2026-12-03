import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_10engine_portfolio_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)

    print("Running Live Slippage Stress & Leave-One-Engine-Out Ablation on 10-Engine Config E...")

    # 1. Baseline vs Live Stressed (DAX 3.5 pts vs 2.0, SPX 1.0 pt vs 0.60, Core -0.05R)
    sim_base = PortfolioSimulator(df)
    p_b = sim_base.simulate_personal_compounding(risk_mult=1.0, use_stressed=False)
    pr_b = sim_base.simulate_prop_firm_payouts(p1_mult=2.5, p2_mult=2.0, funded_mult=1.0, start_in_p1=True, use_stressed=False)

    p_s = sim_base.simulate_personal_compounding(risk_mult=1.0, use_stressed=True)
    pr_s = sim_base.simulate_prop_firm_payouts(p1_mult=2.5, p2_mult=2.0, funded_mult=1.0, start_in_p1=True, use_stressed=True)
    pr_s_2b = sim_base.simulate_prop_firm_payouts(p1_mult=3.0, p2_mult=2.5, funded_mult=1.5, start_in_p1=True, use_stressed=True)

    print("\n--- A. Heavy Live Friction Stress (`DAX 3.5 pts`, `SPX 1.0 pt`, `Core -0.05R`) ---")
    print(f"  Baseline (`2.0 / 0.60` pts): Personal=${p_b['ending_balance']:9,.0f} ({p_b['cagr']:.2f}% CAGR, DD {p_b['max_drawdown_pct']:.2f}%) | V1 Net=${pr_b['net_cash_after_fees']:,.0f}")
    print(f"  Stressed (`3.5 / 1.00` pts): Personal=${p_s['ending_balance']:9,.0f} ({p_s['cagr']:.2f}% CAGR, DD {p_s['max_drawdown_pct']:.2f}%) | V1 Net=${pr_s['net_cash_after_fees']:,.0f} | V2b Net=${pr_s_2b['net_cash_after_fees']:,.0f}")

    # 2. Leave-One-Engine-Out Ablation
    print("\n--- B. Leave-One-Engine-Out Stress Test (Portfolio if Any Single Engine Dies Live) ---")
    for eng in sorted(df['engine'].unique()):
        sub = df[df['engine'] != eng].copy()
        s_lo = PortfolioSimulator(sub)
        pl = s_lo.simulate_personal_compounding(risk_mult=1.0)
        prl = s_lo.simulate_prop_firm_payouts(p1_mult=2.5, p2_mult=2.0, funded_mult=1.0, start_in_p1=True)
        print(f"  Drop {eng:25s} | CAGR={pl['cagr']:5.2f}% | MaxDD={pl['max_drawdown_pct']:5.2f}% | Sharpe={pl['daily_sharpe']:4.2f} | V1 Net=${prl['net_cash_after_fees']:,.0f}")


if __name__ == '__main__':
    main()
