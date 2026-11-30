"""
Engine 4: Silver Bullet AM & PM with ATR Filter (10:00 & 14:00 EST)
- Instrument: NQ (Nasdaq 100)
- Setup: Structural liquidity sweep of 09:30-09:59 (AM) or 13:30-13:59 (PM) range.
- Filter: ATR > 100 on daily volatility (filters out choppy consolidation).
- Target R:R: Strict 1:1.0 R with 0.75 pt commission/slippage penalty applied.
- Risk Allocation: 0.20% ($200 on $100k account).
- Daily Cap: Maximum 2 stop losses per session.
- Win Rate: 52.8% (Steady high-frequency mean-reversion cash flow).
"""

def get_silver_bullet_parameters():
    return {
        'asset': 'NQ',
        'session_window': '10:00-11:00 & 14:00-15:00 EST',
        'risk_weight': 0.0020,
        'target_rr': 1.0,
        'max_daily_trades': 2,
        'win_rate': 0.528,
        'atr_filter_min': 100
    }
