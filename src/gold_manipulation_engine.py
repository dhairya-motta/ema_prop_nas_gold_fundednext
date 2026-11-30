"""
Gold (XAU/USD) Daily Manipulation Candle Engine
Strategy: 24h Outside Bar Liquidity Sweep + 50% Limit Retracement Entry + EMA 20/50 Alignment
"""
import pandas as pd
import numpy as np

class GoldManipulationEngine:
    def __init__(self, fast_ema=20, slow_ema=50, tp_multiple=2.0, friction=0.30):
        self.fast_ema = fast_ema
        self.slow_ema = slow_ema
        self.tp_multiple = tp_multiple
        self.friction = friction

    def resample_daily(self, df_15m: pd.DataFrame) -> pd.DataFrame:
        df = df_15m.sort_values('datetime').set_index('datetime').resample('24h').agg({
            'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'
        }).dropna().reset_index()

        h_l = df['high'] - df['low']
        h_pc = (df['high'] - df['close'].shift(1)).abs()
        l_pc = (df['low'] - df['close'].shift(1)).abs()
        tr = pd.concat([h_l, h_pc, l_pc], axis=1).max(axis=1)
        df['atr14'] = tr.rolling(14, min_periods=5).mean()
        df['year'] = df['datetime'].dt.year

        df['ema_20'] = df['close'].ewm(span=self.fast_ema, adjust=False).mean()
        df['ema_50'] = df['close'].ewm(span=self.slow_ema, adjust=False).mean()
        return df

    def extract_trades(self, df_daily: pd.DataFrame) -> pd.DataFrame:
        highs = df_daily['high'].values
        lows = df_daily['low'].values
        opens = df_daily['open'].values
        closes = df_daily['close'].values
        dts = df_daily['datetime'].values
        years = df_daily['year'].values
        ema20 = df_daily['ema_20'].values
        ema50 = df_daily['ema_50'].values
        n = len(df_daily)

        prev_lows = lows[:-1]
        prev_highs = highs[:-1]
        cur_lows = lows[1:]
        cur_highs = highs[1:]
        cur_opens = opens[1:]
        cur_closes = closes[1:]

        is_outside = (cur_lows < prev_lows) & (cur_highs > prev_highs)
        is_green = cur_closes > cur_opens
        is_red = cur_closes < cur_opens

        bull_signals = is_outside & is_green
        bear_signals = is_outside & is_red
        sig_indices = np.where(bull_signals | bear_signals)[0] + 1

        trades = []
        in_t = -1

        for i in sig_indices:
            if i < 50 or i >= n - 10 or i <= in_t:
                continue

            is_long = bull_signals[i - 1]
            candle_h = highs[i]
            candle_l = lows[i]

            # EMA 20/50 alignment filter
            if is_long and ema20[i] < ema50[i]:
                continue
            elif not is_long and ema20[i] > ema50[i]:
                continue

            # 50% limit retracement entry
            entry_p = (candle_h + candle_l) / 2.0
            sl_p = candle_l if is_long else candle_h
            risk_pts = entry_p - sl_p if is_long else sl_p - entry_p
            if risk_pts < 0.5:
                continue

            # Fill check within 3 days
            fill_k = -1
            for check_idx in range(i + 1, min(i + 4, n)):
                if is_long and lows[check_idx] <= entry_p:
                    fill_k = check_idx
                    break
                elif not is_long and highs[check_idx] >= entry_p:
                    fill_k = check_idx
                    break

            if fill_k == -1:
                continue

            tp_p = (entry_p + self.tp_multiple * risk_pts) if is_long else (entry_p - self.tp_multiple * risk_pts)

            pnl_pts = 0
            ex = min(fill_k + 120, n - 1)
            for k in range(fill_k, min(fill_k + 120, n)):
                ex = k
                if is_long:
                    if lows[k] <= sl_p:
                        pnl_pts = -risk_pts
                        break
                    if highs[k] >= tp_p:
                        pnl_pts = self.tp_multiple * risk_pts
                        break
                else:
                    if highs[k] >= sl_p:
                        pnl_pts = -risk_pts
                        break
                    if lows[k] <= tp_p:
                        pnl_pts = self.tp_multiple * risk_pts
                        break

            in_t = ex
            net_pts = pnl_pts - self.friction
            trades.append({
                'entry_dt': pd.to_datetime(dts[fill_k]),
                'exit_dt': pd.to_datetime(dts[ex]),
                'year': years[ex],
                'r_mult': net_pts / risk_pts,
                'asset': 'GOLD'
            })

        return pd.DataFrame(trades)
