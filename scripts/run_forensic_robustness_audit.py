import os, sys
import numpy as np
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.portfolio_simulator import PortfolioSimulator


def calc_darwinex_stats(pf_df, risk_mult):
    sim = PortfolioSimulator(pf_df, start_capital=100000.0)
    res = sim.simulate_personal_compounding(risk_mult=risk_mult)
    df_t = sim.trades_df.copy()
    df_t['eq'] = res['trade_eq']

    all_bdays = pd.date_range(df_t['exit_date'].min(), df_t['exit_date'].max(), freq='B')
    daily_eq = df_t.groupby('exit_date')['eq'].last().reindex(all_bdays).ffill().fillna(100000.0)
    daily_ret = daily_eq.pct_change().dropna()
    active_daily = daily_ret[daily_ret != 0.0]

    weekly_ret = daily_eq.resample('W-FRI').last().dropna().pct_change().dropna()
    init_s = pd.Series([100000.0], index=[pd.Timestamp('2014-12-31')])
    monthly_ret = pd.concat([init_s, daily_eq.resample('ME').last().dropna()]).pct_change().dropna()

    roll21 = daily_eq.pct_change(21).dropna()
    var95_full = abs(float(np.percentile(roll21, 5))) * 100.0
    var95_curr = abs(float(np.percentile(roll21.iloc[-252:], 5))) * 100.0
    var95_min = abs(float(roll21.rolling(252).quantile(0.05).max())) * 100.0
    var95_max = abs(float(roll21.rolling(252).quantile(0.05).min())) * 100.0
    return {
        'mult': risk_mult,
        'total_ret_pct': (res['ending_balance'] / 100000.0 - 1.0) * 100.0,
        'ending_bal': res['ending_balance'],
        'cagr': res['cagr'],
        'max_dd': res['max_drawdown_pct'],
        'sharpe': res['daily_sharpe'],
        'var95_full': var95_full,
        'var95_curr': var95_curr,
        'var95_min': var95_min,
        'var95_max': var95_max,
        'scale_65': 6.5 / var95_full if var95_full > 0 else 1.0,
        'avg_daily_act': float(active_daily.abs().mean()) * 100.0,
        'avg_weekly': float(weekly_ret.abs().mean()) * 100.0,
        'avg_monthly': float(monthly_ret.abs().mean()) * 100.0,
        'worst_day': float(daily_ret.min()) * 100.0,
        'worst_week': float(weekly_ret.min()) * 100.0,
        'worst_month': float(monthly_ret.min()) * 100.0,
        'pos_months': int((monthly_ret > 0).sum()),
        'tot_months': len(monthly_ret),
    }


def main():
    repo_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    data_path = os.path.join(repo_dir, 'data', 'master_10engine_portfolio_trades_2015_2026.parquet')
    pf = pd.read_parquet(data_path)
    pf['exit_dt'] = pd.to_datetime(pf['exit_dt']).dt.tz_localize(None)
    pf = pf.sort_values('exit_dt').reset_index(drop=True)

    print(f"1. MAX LOSS STREAKS & LONGEST UNDERWATER DURATION ({len(pf):,} Trades, 10-Engine Config E):")
    for eng, g in pf.groupby('engine'):
        g = g.sort_values('exit_dt')
        ls = (g['r_mult'] <= 0).to_numpy()
        max_s = cur = 0
        for x in ls:
            cur = (cur + 1) if x else 0
            max_s = max(max_s, cur)
        top5 = g['r_mult'].nlargest(5).sum()
        tot = g['r_mult'].sum()
        print(f"  {eng:26s} | N={len(g):4d} | WR={(g['r_mult']>0).mean()*100:4.1f}% | MaxLossStreak={max_s:2d} | TotR={tot:+6.1f} | Ex-Top5={(tot-top5):+6.1f} R")

    res_1x = PortfolioSimulator(pf).simulate_personal_compounding(1.0)
    pk = -1.0; pk_dt = pf['exit_dt'].iloc[0]; max_uw = 0; uw_span = (None, None)
    for ev, dtv in zip(res_1x['trade_eq'], pf['exit_dt']):
        if ev >= pk:
            pk = ev; pk_dt = dtv
        else:
            du = (dtv - pk_dt).days
            if du > max_uw:
                max_uw = du; uw_span = (pk_dt.date(), dtv.date())
    print(f"  Longest Underwater Duration (1.0x): {max_uw} calendar days ({uw_span[0]} -> {uw_span[1]})")

    print("\n2. HOME-RUN OUTLIER REMOVAL STRESS (`1.0x` Personal, Removing Top K Dollar-Weighted Wins):")
    pf['weighted_r'] = pf['r_mult'] * pf['risk_weight']
    for k in [0, 10, 20, 40, 60]:
        sub = pf if k == 0 else pf.drop(index=pf['weighted_r'].nlargest(k).index).sort_values('exit_dt').reset_index(drop=True)
        rs = PortfolioSimulator(sub).simulate_personal_compounding(1.0)
        print(f"  Drop Top {k:2d} Wins | End=${rs['ending_balance']:8,.0f} | CAGR={rs['cagr']:5.2f}% | MaxDD=-{rs['max_drawdown_pct']:5.2f}% | Sharpe={rs['daily_sharpe']:.2f}")

    print("\n3. CHRONOLOGICAL OUT-OF-SAMPLE REGIME SPLITS (`1.0x` Personal):")
    for lbl, y0, y1 in [("IS (2015–2020)", 2015, 2020), ("OOS1 (2021–2024)", 2021, 2024), ("Forward (2025–2026)", 2025, 2026)]:
        sub = pf[(pf['year'] >= y0) & (pf['year'] <= y1)].copy()
        rs = PortfolioSimulator(sub).simulate_personal_compounding(1.0)
        print(f"  {lbl:20s} | Trades={len(sub):4d} | CAGR={rs['cagr']:5.2f}% | MaxDD=-{rs['max_drawdown_pct']:5.2f}% | Sharpe={rs['daily_sharpe']:.2f}")

    print("\n4. DARWINEX BENCHMARK METRICS (`1.0x Base` & `1.5x Mildly Risky` vs `6.5%` Target VaR):")
    for rm in [1.0, 1.5]:
        d = calc_darwinex_stats(pf, rm)
        print(
            f"  {rm:.1f}x Tier | Ret=+{d['total_ret_pct']:7.2f}% (${d['ending_bal']:,.0f}, CAGR {d['cagr']:.2f}%) | "
            f"DD=-{d['max_dd']:.2f}% | VaR95={d['var95_full']:.2f}% (Curr {d['var95_curr']:.2f}%, {d['var95_min']:.2f}..{d['var95_max']:.2f}%) | "
            f"DARWIN Scale=~{d['scale_65']:.2f}x | Avg(D/W/M)=+/-{d['avg_daily_act']:.2f}%/{d['avg_weekly']:.2f}%/{d['avg_monthly']:.2f}% | "
            f"Worst(D/W/M)={d['worst_day']:.2f}%/{d['worst_week']:.2f}%/{d['worst_month']:.2f}% | PosMo={d['pos_months']}/{d['tot_months']}"
        )


if __name__ == '__main__':
    main()
