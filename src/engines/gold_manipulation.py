"""
Engine 1: Gold Daily Manipulation Strategy (2015 - Oct 2026)
- Instrument: XAUUSD (Gold Spot / Futures)
- Setup: Daily Outside Manipulation Bars filtered by Daily 20/50 EMA trend.
- Execution: Limit order at 50% midpoint of the outside candle (72h validity, 15m fill check).
- Target R:R: 1:1.97 R net (2.0R minus spread & commission).
- Risk Allocation: 0.35% ($350 on $100k account) in Zero-Blowout Core.
- Audited 2015-2026: 234 trades, 44.0% WR, +71.9 R, PF 1.55 (t = +3.18).
"""

def get_gold_parameters():
    return {
        'asset': 'XAUUSD',
        'timeframe': 'Daily / 15m limit fill',
        'risk_weight': 0.0035,
        'target_rr': 1.97,
        'win_rate': 0.440,
        'profit_factor': 1.55,
    }
