"""
Engine 3: Fibo London Variant B Strategy (02:30 - 05:00 AM EST)
- Instrument: NQ (Nasdaq 100) / DAX
- Setup: Tracks pre-market range (01:10 - 02:22 EST), waits for impulse breakout.
- Entry: 23.6% - 40.0% Fibonacci retracement pocket (or Limit order at 33.0%).
- Target R:R: 1:2.0 R (Stop loss placed at 0% Fib impulse extreme).
- Risk Allocation: 0.25% ($250 on $100k account).
- Daily Cap: Maximum 2 stop losses per session.
"""

def get_fibo_london_parameters():
    return {
        'asset': 'NQ',
        'session_window': '02:30 - 05:00 EST',
        'risk_weight': 0.0025,
        'target_rr': 2.0,
        'max_daily_trades': 2,
        'win_rate': 0.346
    }
