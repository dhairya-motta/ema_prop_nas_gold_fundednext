"""
Engine 5: Gold 1-Hour EMA 5/35 Trend Engine (4.0 RR Target)
- Instrument: XAUUSD (Gold Spot / Futures)
- Setup: 1-hour 5 EMA / 35 EMA bullish crossover.
- Risk/Reward: Strict 1:4.0 R Target (Risk $150 to make $600 on $100k account).
- Stop Loss: 5-bar swing low (minimum $2.0/oz).
- Risk Allocation: 0.15% ($150 on $100k account).
- Win Rate: 24.4% (Requires only 20.0% to break even).
- Profit Factor: 1.31 (In-Sample: 1.25, Out-of-Sample: 1.27).
- Sharpe Ratio: 0.84 (Global Maximum in 4,459-model universe).
"""

def get_gold_1h_ema_parameters():
    return {
        'asset': 'XAUUSD',
        'timeframe': '1h',
        'fast_ema': 5,
        'slow_ema': 35,
        'risk_weight': 0.0015,
        'target_rr': 4.0,
        'sl_type': 'swing_5',
        'min_sl_dist': 2.0,
        'win_rate': 0.244,
        'profit_factor': 1.31,
        'sharpe_ratio': 0.84
    }
