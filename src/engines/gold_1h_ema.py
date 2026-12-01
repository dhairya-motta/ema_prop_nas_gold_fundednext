"""
Engine 3 (Formerly Engine 5): Gold 1-Hour EMA 5/35 Trend Engine (4.0 RR Target)
- Instrument: XAUUSD (Gold Spot / Futures)
- Setup: 1-hour 24h continuous, Long-Only 5 EMA / 35 EMA bullish crossover.
- Execution: Next-bar open, SL = 5-bar swing low (min $2.00/oz), $0.30/oz friction + gap check.
- Risk/Reward: Strict 1:4.0 R Target (400-bar max hold).
- Risk Allocation: 0.15% ($150 on $100k account) in Zero-Blowout Core.
- Audited 2015-2026: 620 trades, 24.7% WR, +148.9 R, PF 1.33 (t = +2.79).
"""

def get_gold_1h_ema_parameters():
    return {
        'asset': 'XAUUSD',
        'timeframe': '1h (24h continuous)',
        'direction': 'long_only',
        'fast_ema': 5,
        'slow_ema': 35,
        'risk_weight': 0.0015,
        'target_rr': 4.0,
        'sl_type': 'swing_5',
        'min_sl_dist': 2.0,
        'friction_usd_oz': 0.30,
        'win_rate': 0.247,
        'profit_factor': 1.33,
    }
