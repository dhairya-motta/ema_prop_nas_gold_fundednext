"""
Engine 2: Dhairya 60/180 EMA 10RR Trend Engine (Midday 11:00 - 15:30 EST)
- Instrument: NQ (Nasdaq 100 Futures / CFDs)
- Setup: 15-minute 60 EMA / 180 EMA bullish/bearish crossover.
- Risk/Reward: Strict 1:10.0 R Target (Risk $200 to make $2,000 on $100k account).
- Risk Allocation: 0.20% ($200 on $100k account).
- Win Rate: 15.6% (Requires only 9.1% to break even; generates +355.2 R net).
- Daily Cap: Maximum 1 trade per day.
"""

def get_dhairya_ema_parameters():
    return {
        'asset': 'NQ',
        'session_window': '11:00 - 15:30 EST',
        'fast_ema': 60,
        'slow_ema': 180,
        'risk_weight': 0.0020,
        'target_rr': 10.0,
        'max_daily_trades': 1,
        'win_rate': 0.156
    }
