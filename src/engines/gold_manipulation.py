"""
Engine 1: Gold Daily Manipulation Strategy (08:00 - 09:30 AM EST)
- Instrument: XAUUSD (Gold)
- Setup: Daily Outside Manipulation Bars filtered by Daily 20/50 EMA trend.
- Execution: Limit order at 50% midpoint of the outside candle.
- Target R:R: 1:1.97 R (2.0R minus raw spread & commission).
- Risk Allocation: 0.40% ($400 on $100k account).
- Daily Cap: Maximum 1 trade per day.
"""

def get_gold_parameters():
    return {
        'asset': 'XAUUSD',
        'session_window': '08:00 - 09:30 EST',
        'risk_weight': 0.0040,
        'target_rr': 1.97,
        'max_daily_trades': 1,
        'win_rate': 0.423
    }
