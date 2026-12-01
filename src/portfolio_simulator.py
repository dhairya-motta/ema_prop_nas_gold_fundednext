import numpy as np
import pandas as pd


class PortfolioSimulator:
    """
    Institutional Multi-Asset Portfolio Simulator supporting:
    - Compounding Equity Parity (Personal Account)
    - Daily / Monthly Risk-Adjusted Ratios (Sharpe & Sortino)
    - Prop Firm Continuous Payout Rinsing ($100k - $300k Allocation)
    """

    def __init__(self, trades_df, start_capital=100000.0):
        df = trades_df.copy()
        df['entry_dt'] = pd.to_datetime(df['entry_dt']).dt.tz_localize(None)
        df['date'] = pd.to_datetime(df['date'])
        self.trades_df = df.sort_values('entry_dt').reset_index(drop=True)
        self.start_capital = start_capital
        self.years_span = max(
            (self.trades_df['date'].max() - self.trades_df['date'].min()).days / 365.25,
            1.0,
        )

    def simulate_personal_compounding(self, friction_r=0.0):
        """Simulates trade-by-trade geometric compounding on personal capital."""
        b = self.start_capital
        pk = b
        max_dd = 0.0
        equity_series = [b]
        times = [self.trades_df['entry_dt'].iloc[0]]

        df_calc = self.trades_df.copy()
        trade_eq = []
        for _, row in df_calc.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            b += b * (rk * r)
            equity_series.append(b)
            trade_eq.append(b)
            times.append(row['entry_dt'])
            if b > pk:
                pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd:
                max_dd = d

        df_calc['comp_eq'] = trade_eq
        all_bdays = pd.date_range(df_calc['date'].min(), df_calc['date'].max(), freq='B')
        daily_eq = (
            df_calc.groupby('date')['comp_eq']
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

        num_years = len(df_calc['year'].unique())
        cagr = ((b / self.start_capital) ** (1.0 / max(num_years, 1)) - 1.0) * 100.0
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
        friction_r=0.0,
    ):
        """Simulates prop firm funded account mechanics with continuous cash rinsing."""
        b = self.start_capital
        min_bal = self.start_capital
        blown = 0
        cash_wired = 0.0
        checks = 0
        years_sorted = sorted(self.trades_df['year'].unique())
        yearly_cash = {int(y): 0.0 for y in years_sorted}
        yearly_checks = {int(y): 0 for y in years_sorted}

        for _, row in self.trades_df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            y = int(row['year'])
            b += self.start_capital * (rk * r)

            if b < min_bal:
                min_bal = b
            if b <= self.start_capital - max_dd_limit:
                blown += 1
                b = self.start_capital

            if b >= self.start_capital + payout_buffer:
                profit = b - self.start_capital
                cash = profit * split
                cash_wired += cash
                checks += 1
                yearly_cash[y] += cash
                yearly_checks[y] += 1
                b = self.start_capital

        return {
            'total_cash_wired': cash_wired,
            'total_checks': checks,
            'blown_accounts': blown,
            'min_balance': min_bal,
            'yearly_cash': yearly_cash,
            'yearly_checks': yearly_checks,
            'avg_check_size': cash_wired / checks if checks > 0 else 0.0,
        }
