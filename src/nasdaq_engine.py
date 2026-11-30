"""
NASDAQ 15m Intraday Trading Engine
Strategy: 20/40 EMA Crossover with EMA 26 Runner Exit & 10:00 AM ET Filter
"""
import pandas as pd
import numpy as np

class NasdaqEngine:
    def __init__(self, fast_ema=20, slow_ema=40, runner_ema=26, atr_period=14, friction=1.5):
        self.fast_ema = fast_ema
        self.slow_ema = slow_ema
        self.runner_ema = runner_ema
        self.atr_period = atr_period
        self.friction = friction

    def compute_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy().sort_values('datetime').reset_index(drop=True)
        h_l = df['high'] - df['low']
        h_pc = (df['high'] - df['close'].shift(1)).abs()
        l_pc = (df['low'] - df['close'].shift(1)).abs()
        tr = pd.concat([h_l, h_pc, l_pc], axis=1).max(axis=1)
        df['atr14'] = tr.rolling(self.atr_period, min_periods=5).mean()
        df['year'] = df['datetime'].dt.year

        df['f_ema'] = df['close'].ewm(span=self.fast_ema, adjust=False).mean()
        df['s_ema'] = df['close'].ewm(span=self.slow_ema, adjust=False).mean()
        df['ema_26'] = df['close'].ewm(span=self.runner_ema, adjust=False).mean()
        return df

    def extract_trades(self, df_bars: pd.DataFrame, entry_start='10:00:00', entry_end='16:00:00', min_risk=10.0, max_risk=200.0) -> pd.DataFrame:
        df = self.compute_indicators(df_bars)
        highs = df['high'].values
        lows = df['low'].values
        closes = df['close'].values
        atrs = df['atr14'].values
        dts = df['datetime'].values
        years = df['year'].values
        times = df['datetime'].dt.time.values
        f_vals = df['f_ema'].values
        s_vals = df['s_ema'].values
        ema26_vals = df['ema_26'].values
        n = len(df)

        t_start = pd.to_datetime(entry_start).time()
        t_end = pd.to_datetime(entry_end).time()

        diff = f_vals - s_vals
        bull_signals = (diff[1:] > 0) & (diff[:-1] <= 0)
        bear_signals = (diff[1:] < 0) & (diff[:-1] >= 0)
        sig_indices = np.where(bull_signals | bear_signals)[0] + 1

        trades = []
        in_trade_until = -1

        for i in sig_indices:
            if i < 50 or i >= n - 5 or i <= in_trade_until:
                continue

            trade_time = times[i]
            if trade_time < t_start or trade_time > t_end:
                continue

            is_long = bull_signals[i - 1]
            entry_p = closes[i]
            curr_atr = atrs[i] if not np.isnan(atrs[i]) else 15.0
            risk = min(max(2.0 * curr_atr, min_risk), max_risk)
            sl_p = (entry_p - risk) if is_long else (entry_p + risk)

            trade_active = True
            pnl = 0
            exit_idx = min(i + 200, n - 1)

            for k in range(i + 1, min(i + 200, n)):
                h_k = highs[k]
                l_k = lows[k]
                c_k = closes[k]
                exit_idx = k

                if is_long:
                    if l_k <= sl_p:
                        pnl = -risk
                        trade_active = False
                        break
                    if c_k < ema26_vals[k] or diff[k] < 0:
                        pnl = c_k - entry_p
                        trade_active = False
                        break
                else:
                    if h_k >= sl_p:
                        pnl = -risk
                        trade_active = False
                        break
                    if c_k > ema26_vals[k] or diff[k] > 0:
                        pnl = entry_p - c_k
                        trade_active = False
                        break

            if trade_active:
                pnl = (closes[exit_idx] - entry_p) if is_long else (entry_p - closes[exit_idx])

            in_trade_until = exit_idx
            net_pts = pnl - self.friction
            trades.append({
                'entry_dt': pd.to_datetime(dts[i]),
                'exit_dt': pd.to_datetime(dts[exit_idx]),
                'year': years[exit_idx],
                'r_mult': net_pts / risk,
                'asset': 'NASDAQ'
            })

        return pd.DataFrame(trades)
