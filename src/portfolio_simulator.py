import numpy as np
import pandas as pd

class PortfolioSimulator:
    """
    Institutional Multi-Asset Portfolio Simulator supporting:
    - Compounding Equity Parity (Personal Account)
    - Prop Firm Continuous Payout Rinsing ($100k - $300k Allocation)
    - 2-Phase Prop Evaluation Challenge Simulation (8% Phase 1 / 5% Phase 2 vs 5% Daily / 10% Max DD)
    """
    def __init__(self, trades_df, start_capital=100000.0):
        self.trades_df = trades_df.sort_values('entry_dt').reset_index(drop=True)
        self.start_capital = start_capital

    def simulate_personal_compounding(self, friction_r=0.0):
        """
        Simulates bar-by-bar geometric compounding on personal capital.
        """
        b = self.start_capital
        pk = b
        max_dd = 0.0
        equity_series = [b]
        times = [self.trades_df['entry_dt'].iloc[0]]
        
        for _, row in self.trades_df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            b += b * (rk * r)
            equity_series.append(b)
            times.append(row['entry_dt'])
            if b > pk: pk = b
            d = (pk - b) / pk * 100.0
            if d > max_dd: max_dd = d
            
        cagr = ((b / self.start_capital) ** (1 / 10.0) - 1.0) * 100.0
        calmar = cagr / max_dd if max_dd > 0 else 0
        return {
            'ending_balance': b,
            'net_profit': b - self.start_capital,
            'cagr': cagr,
            'max_drawdown_pct': max_dd,
            'calmar_ratio': calmar,
            'equity_series': equity_series,
            'times': times
        }

    def simulate_prop_firm_payouts(self, payout_buffer=2500.0, split=0.80, friction_r=0.0):
        """
        Simulates prop firm funded account mechanics with continuous cash rinsing.
        """
        b = self.start_capital
        cash_wired = 0.0
        checks = 0
        yearly_cash = {y: 0.0 for y in range(2015, 2025)}
        yearly_checks = {y: 0 for y in range(2015, 2025)}
        
        for _, row in self.trades_df.iterrows():
            rk = row['risk_weight']
            r = row['r_mult'] - friction_r
            y = row['year']
            b += b * (rk * r)
            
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
            'yearly_cash': yearly_cash,
            'yearly_checks': yearly_checks,
            'avg_check_size': cash_wired / checks if checks > 0 else 0
        }
