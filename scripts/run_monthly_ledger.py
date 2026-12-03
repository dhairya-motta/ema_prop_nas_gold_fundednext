import os, sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def print_monthly_prop_table(title, sim, res):
    print("\n" + "=" * 124)
    print(title)
    print("=" * 124)
    print("  Events:", " | ".join(res['events']))
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    print(f"{'Year':>4} | " + " | ".join(f"{m:>8}" for m in months) + f" | {'$100kNet':>8} | {'$300kNet':>9}")
    print("-" * 135)
    mc = res['monthly_cash']
    mn = res['monthly_checks']
    ms = res['monthly_status']
    for y in range(2015, 2027):
        row_s = []
        ytot = 0.0
        for mo in range(1, 13):
            p = pd.Period(f"{y}-{mo:02d}", freq='M')
            if p not in mc.index:
                row_s.append(f"{'---':>8}")
            else:
                c = mc[p]; n = mn[p]; st = ms[p]
                if c > 0:
                    ytot += c
                    row_s.append(f"${c/1000:4.1f}k({n})" if n > 1 else f" ${c:6,.0f}")
                elif st in ('EVAL_P1', 'EVAL_P2', 'FAIL->P1', 'RE-FUND'):
                    row_s.append(f"{st[:8]:>8}")
                else:
                    row_s.append(f"{'.':>8}")
        print(f"{y:4d} | " + " | ".join(row_s) + f" | ${ytot:7,.0f} | ${ytot*3:8,.0f}")
    print(f"  Total Net Cash Wired (after $499 fees): ${res['net_cash_after_fees']:,.2f} ({res['total_checks']} checks, $300k=${res['net_cash_after_fees']*3:,.2f})")


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_10engine_portfolio_trades_2015_2026.parquet')
    df = pd.read_parquet(data_path)
    df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)

    sim = PortfolioSimulator(df, start_capital=100000.0)

    def print_personal_month_table(label, mult):
        pers = sim.simulate_personal_compounding(risk_mult=mult)
        df_calc = sim.trades_df.copy()
        df_calc['eq'] = pers['trade_eq']
        df_calc['ym'] = df_calc['exit_dt'].dt.to_period('M')
        all_m = pd.period_range('2015-01', '2026-11', freq='M')
        m_end = df_calc.groupby('ym')['eq'].last().reindex(all_m).ffill().fillna(100000.0)
        m_ret = (m_end / m_end.shift(1).fillna(100000.0) - 1.0) * 100.0

        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        print("\n" + "=" * 122)
        print(f"{label} (End ${pers['ending_balance']:,.0f} | CAGR {pers['cagr']:.2f}% | MaxDD -{pers['max_drawdown_pct']:.2f}% | Sharpe {pers['daily_sharpe']:.2f} | PosMo {(m_ret>0).sum()}/{len(m_ret)})")
        print("=" * 122)
        print(f"{'Year':>4} | " + " | ".join(f"{m:>6}" for m in months) + f" | {'YrRet%':>7} | {'EndEquity':>11}")
        print("-" * 122)
        prev_y = 100000.0
        for y in range(2015, 2027):
            vals = []
            for mo in range(1, 13):
                p = pd.Period(f"{y}-{mo:02d}", freq='M')
                vals.append(f"{m_ret[p]:+5.1f}%" if p in m_ret.index else f"{'---':>6}")
            end_p = pd.Period(f"{y}-11" if y == 2026 else f"{y}-12", freq='M')
            y_end = m_end[end_p]
            y_ret = (y_end / prev_y - 1.0) * 100.0
            print(f"{y:4d} | " + " | ".join(vals) + f" | {y_ret:+6.1f}% | ${y_end:10,.0f}")
            prev_y = y_end

    # 1. Personal $100k Monthly Return Matrices (1.0x Base & 1.5x Mild Risky)
    print_personal_month_table("1A. PERSONAL $100,000 COMPOUNDING MONTHLY RETURNS (1.0x BASE | 10-Engine Config E)", 1.0)
    print_personal_month_table("1B. PERSONAL $100,000 COMPOUNDING MONTHLY RETURNS (1.5x MILD RISKY | 10-Engine Config E)", 1.5)

    # 2. FundedNext Monthly Ledgers (Start-at-P1, 21d/14d Cooldown)
    r_v1 = sim.simulate_prop_firm_payouts(p1_mult=2.5, p2_mult=2.0, funded_mult=1.00, start_in_p1=True)
    r_v2b_safe = sim.simulate_prop_firm_payouts(p1_mult=2.25, p2_mult=2.0, funded_mult=1.50, start_in_p1=True)
    r_v2b = sim.simulate_prop_firm_payouts(p1_mult=3.0, p2_mult=2.5, funded_mult=1.50, start_in_p1=True)
    r_v2d = sim.simulate_prop_firm_payouts(p1_mult=3.5, p2_mult=2.5, funded_mult=2.00, start_in_p1=True)

    print_monthly_prop_table("2. FUNDEDNEXT V1 SAFE MAX-SAFETY (2.5x P1 / 2.0x P2 -> 1.00x Funded | 21d/14d Rule)", sim, r_v1)
    print_monthly_prop_table("3. FUNDEDNEXT V2b-FLOATSAFE (2.25x P1 / 2.0x P2 -> 1.50x Funded | 21d/14d Rule)", sim, r_v2b_safe)
    print_monthly_prop_table("4. FUNDEDNEXT V2b CLOSED-REF (3.0x P1 / 2.5x P2 -> 1.50x Funded | 21d/14d Rule)", sim, r_v2b)
    print_monthly_prop_table("5. FUNDEDNEXT V2d FULL 2x FUNDED (3.5x P1 / 2.5x P2 -> 2.00x Funded | 21d/14d Rule)", sim, r_v2d)


if __name__ == '__main__':
    main()
