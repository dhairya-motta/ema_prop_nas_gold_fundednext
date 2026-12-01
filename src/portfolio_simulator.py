import numpy as np
import pandas as pd


class PortfolioSimulator:
    """
    Multi-Asset 5-Engine Portfolio Simulator (`Config E`, 2015 - Nov 2026):
    - Realized trade-close ordering (`exit_dt`)
    - Geometric Personal Compounding across risk multipliers (1.0x Base -> 4.0x Super Aggr)
    - FundedNext Static Prop Simulation ($100k, -$10k Static floor, -$5k Daily Loss Limit,
      21-day first payout / 14-day cycle cooldown, 80% profit split, asymmetric P1 +8% / P2 +5%
      re-pass multipliers, and Start-at-P1 or Start-Funded lifecycle modes)
    """

    def __init__(self, trades_df, start_capital=100000.0):
        df = trades_df.copy()
        df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
        df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)
        df['entry_date'] = df['entry_dt'].dt.normalize()
        df['exit_date'] = df['exit_dt'].dt.normalize()
        self.trades_df = df.sort_values('exit_dt').reset_index(drop=True)
        self.start_capital = start_capital
        self.years_span = max(
            (self.trades_df['exit_date'].max() - self.trades_df['exit_date'].min()).days / 365.25,
            1.0,
        )

    def _get_r_series(self, friction_r=0.0, use_stressed=False):
        col = 'r_mult_stressed' if (use_stressed and 'r_mult_stressed' in self.trades_df.columns) else 'r_mult'
        return self.trades_df[col].to_numpy(dtype=np.float64) - friction_r

    def simulate_personal_compounding(self, risk_mult=1.0, friction_r=0.0, use_stressed=False):
        """Simulates trade-by-trade geometric compounding on realized close order (`exit_dt`)."""
        b = self.start_capital
        pk = b
        max_dd = 0.0
        equity_series = [b]
        times = [self.trades_df['exit_dt'].iloc[0]]

        r_vals = self._get_r_series(friction_r=friction_r, use_stressed=use_stressed)
        rk_vals = self.trades_df['risk_weight'].to_numpy(dtype=np.float64) * risk_mult

        trade_eq = np.empty(len(r_vals), dtype=np.float64)
        for i in range(len(r_vals)):
            b += b * (rk_vals[i] * r_vals[i])
            if b <= 0:
                b = 1.0
            equity_series.append(b)
            trade_eq[i] = b
            times.append(self.trades_df['exit_dt'].iloc[i])
            if b > pk:
                pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd:
                max_dd = d

        df_calc = self.trades_df[['exit_date']].copy()
        df_calc['comp_eq'] = trade_eq
        all_bdays = pd.date_range(df_calc['exit_date'].min(), df_calc['exit_date'].max(), freq='B')
        daily_eq = (
            df_calc.groupby('exit_date')['comp_eq']
            .last()
            .reindex(all_bdays)
            .ffill()
            .fillna(self.start_capital)
        )
        daily_ret = daily_eq.pct_change().dropna()
        daily_sharpe = (
            (daily_ret.mean() / daily_ret.std(ddof=1)) * np.sqrt(252)
            if daily_ret.std(ddof=1) > 0
            else 0.0
        )
        downside = daily_ret[daily_ret < 0]
        down_std = np.sqrt((downside ** 2).mean()) if len(downside) > 0 else 0.0
        daily_sortino = (daily_ret.mean() / down_std) * np.sqrt(252) if down_std > 0 else 0.0

        cagr = ((b / self.start_capital) ** (1.0 / self.years_span) - 1.0) * 100.0
        calmar = cagr / max_dd if max_dd > 0 else 0.0

        return {
            'ending_balance': b,
            'net_profit': b - self.start_capital,
            'cagr': cagr,
            'max_drawdown_pct': max_dd,
            'calmar_ratio': calmar,
            'daily_sharpe': daily_sharpe,
            'daily_sortino': daily_sortino,
            'equity_series': equity_series,
            'times': times,
            'trade_eq': trade_eq,
        }

    def simulate_prop_firm_payouts(
        self,
        payout_buffer=2000.0,
        max_dd_limit=10000.0,
        daily_dd_limit=5000.0,
        first_payout_days=21,
        payout_cycle_days=14,
        split=0.80,
        eval_fee=499.0,
        p1_mult=1.0,
        p2_mult=1.0,
        funded_mult=1.0,
        start_in_p1=False,
        friction_r=0.0,
        use_stressed=False,
    ):
        """
        Simulates FundedNext Static rules with 21d first / 14d cycle cooldowns,
        -$5k daily loss limit, -$10k static hard breach, and asymmetric P1(+8%)/P2(+5%) re-passes.
        """
        phase = 'P1' if start_in_p1 else 'FUNDED'
        b = self.start_capital
        min_bal = self.start_capital
        blown_funded = 0
        failed_evals = 0
        fees = eval_fee if start_in_p1 else 0.0
        cash_wired = 0.0
        checks = 0

        first_done = False
        anchor_date = self.trades_df['exit_date'].iloc[0]
        cur_day = None
        day_start = b
        max_daily_drop = 0.0

        years_sorted = sorted(self.trades_df['exit_dt'].dt.year.unique())
        yearly_cash = {int(y): 0.0 for y in years_sorted}
        yearly_checks = {int(y): 0 for y in years_sorted}
        all_m = pd.period_range(self.trades_df['exit_dt'].min().to_period('M'),
                                self.trades_df['exit_dt'].max().to_period('M'), freq='M')
        monthly_cash = {m: 0.0 for m in all_m}
        monthly_checks = {m: 0 for m in all_m}
        monthly_status = {m: phase for m in all_m}
        events = []

        r_vals = self._get_r_series(friction_r=friction_r, use_stressed=use_stressed)
        rk_vals = self.trades_df['risk_weight'].to_numpy(dtype=np.float64)
        exit_dts = self.trades_df['exit_dt'].tolist()
        exit_dates = self.trades_df['exit_date'].tolist()

        funded_days = 0
        prev_d = exit_dates[0]

        for i in range(len(r_vals)):
            dt = exit_dts[i]
            d = exit_dates[i]
            m = dt.to_period('M')
            y = int(dt.year)

            if phase == 'FUNDED':
                funded_days += (d - prev_d).days
            prev_d = d

            if d != cur_day:
                cur_day = d
                day_start = b

            mult = p1_mult if phase == 'P1' else (p2_mult if phase == 'P2' else funded_mult)
            b += self.start_capital * (rk_vals[i] * mult * r_vals[i])
            day_drop = day_start - b
            if day_drop > max_daily_drop:
                max_daily_drop = day_drop

            if phase == 'FUNDED' and b < min_bal:
                min_bal = b

            if b <= self.start_capital - max_dd_limit or day_drop >= daily_dd_limit:
                if phase == 'FUNDED':
                    blown_funded += 1
                    events.append(f"FUNDED BLOWN ({d.date()}): Bal=${b:,.0f} -> Reset -${eval_fee:.0f} -> P1")
                else:
                    failed_evals += 1
                    events.append(f"{phase} FAILED ({d.date()}): Bal=${b:,.0f} -> Reset -${eval_fee:.0f} -> P1")
                fees += eval_fee
                phase = 'P1'
                b = self.start_capital
                day_start = b
                first_done = False
                monthly_status[m] = 'FAIL->P1'
                continue

            if phase == 'P1':
                monthly_status[m] = 'EVAL_P1'
                if b >= self.start_capital + 8000.0:
                    events.append(f"P1 PASSED ({d.date()}) -> P2")
                    phase = 'P2'
                    b = self.start_capital
                    day_start = b
            elif phase == 'P2':
                monthly_status[m] = 'EVAL_P2'
                if b >= self.start_capital + 5000.0:
                    events.append(f"P2 PASSED ({d.date()}) -> FUNDED")
                    monthly_status[m] = 'RE-FUND'
                    phase = 'FUNDED'
                    b = self.start_capital
                    day_start = b
                    first_done = False
                    anchor_date = d
            elif phase == 'FUNDED':
                req = payout_cycle_days if first_done else first_payout_days
                if b >= self.start_capital + payout_buffer and (d - anchor_date).days >= req:
                    profit = b - self.start_capital
                    cash = profit * split
                    cash_wired += cash
                    checks += 1
                    yearly_cash[y] += cash
                    yearly_checks[y] += 1
                    monthly_cash[m] += cash
                    monthly_checks[m] += 1
                    b = self.start_capital
                    day_start = b
                    first_done = True
                    anchor_date = d

        total_days = max((exit_dates[-1] - exit_dates[0]).days, 1)
        return {
            'total_cash_wired': cash_wired,
            'net_cash_after_fees': cash_wired - fees,
            'total_fees': fees,
            'total_checks': checks,
            'blown_accounts': blown_funded,
            'failed_evals': failed_evals,
            'min_balance': min_bal,
            'max_daily_drop': max_daily_drop,
            'funded_pct': funded_days / total_days * 100.0,
            'yearly_cash': yearly_cash,
            'yearly_checks': yearly_checks,
            'monthly_cash': pd.Series(monthly_cash),
            'monthly_checks': pd.Series(monthly_checks),
            'monthly_status': monthly_status,
            'events': events,
            'avg_check_size': cash_wired / checks if checks > 0 else 0.0,
        }
