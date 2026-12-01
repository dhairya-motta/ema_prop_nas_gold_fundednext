import numpy as np
import pandas as pd


class PortfolioSimulator:
    """
    Multi-Asset Portfolio Simulator (Clean 3-Engine Core):
    - Realized trade-close ordering (exit_dt)
    - Geometric Personal Compounding with Daily Sharpe & Sortino
    - FundedNext Static Prop Simulation ($100k, $90k hard floor, 2% rinse @ $102k, 80% split,
      and full $499 Eval P1 +8% / P2 +5% re-pass enforcement on any breach)
    """

    def __init__(self, trades_df, start_capital=100000.0):
        df = trades_df.copy()
        df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
        df['exit_dt'] = pd.to_datetime(df['exit_dt']).dt.tz_localize(None)
        df['exit_date'] = df['exit_dt'].dt.normalize()
        self.trades_df = df.sort_values('exit_dt').reset_index(drop=True)
        self.start_capital = start_capital
        self.years_span = max(
            (self.trades_df['exit_date'].max() - self.trades_df['exit_date'].min()).days / 365.25,
            1.0,
        )

    def simulate_personal_compounding(self, friction_r=0.0):
        """Simulates trade-by-trade geometric compounding on realized close order (exit_dt)."""
        b = self.start_capital
        pk = b
        max_dd = 0.0
        equity_series = [b]
        times = [self.trades_df['exit_dt'].iloc[0]]

        df_calc = self.trades_df.copy()
        trade_eq = []
        for _, row in df_calc.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            b += b * (rk * r)
            equity_series.append(b)
            trade_eq.append(b)
            times.append(row['exit_dt'])
            if b > pk:
                pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd:
                max_dd = d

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
        daily_sortino = (
            (daily_ret.mean() / down_std) * np.sqrt(252) if down_std > 0 else 0.0
        )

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
        }

    def simulate_prop_firm_payouts(
        self,
        payout_buffer=2000.0,
        max_dd_limit=10000.0,
        split=0.80,
        eval_fee=499.0,
        friction_r=0.0,
    ):
        """Simulates FundedNext Static rules with strict hard-breach + P1(+8%)/P2(+5%) re-pass."""
        phase = 'FUNDED'
        b = self.start_capital
        min_bal = self.start_capital
        blown = 0
        fees = 0.0
        cash_wired = 0.0
        checks = 0
        years_sorted = sorted(self.trades_df['exit_dt'].dt.year.unique())
        yearly_cash = {int(y): 0.0 for y in years_sorted}
        yearly_checks = {int(y): 0 for y in years_sorted}

        for _, row in self.trades_df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            y = int(row['exit_dt'].year)
            b += self.start_capital * (rk * r)

            if phase == 'FUNDED' and b < min_bal:
                min_bal = b

            if b <= self.start_capital - max_dd_limit:
                blown += 1
                fees += eval_fee
                phase = 'P1'
                b = self.start_capital
                continue

            if phase == 'P1' and b >= self.start_capital + 8000.0:
                phase = 'P2'
                b = self.start_capital
            elif phase == 'P2' and b >= self.start_capital + 5000.0:
                phase = 'FUNDED'
                b = self.start_capital
            elif phase == 'FUNDED' and b >= self.start_capital + payout_buffer:
                profit = b - self.start_capital
                cash = profit * split
                cash_wired += cash
                checks += 1
                yearly_cash[y] += cash
                yearly_checks[y] += 1
                b = self.start_capital

        return {
            'total_cash_wired': cash_wired,
            'net_cash_after_fees': cash_wired - fees,
            'total_fees': fees,
            'total_checks': checks,
            'blown_accounts': blown,
            'min_balance': min_bal,
            'yearly_cash': yearly_cash,
            'yearly_checks': yearly_checks,
            'avg_check_size': cash_wired / checks if checks > 0 else 0.0,
        }
