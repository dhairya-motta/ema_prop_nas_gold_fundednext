"""
Engine 2: Dhairya 60/180 EMA 10RR Trend Engine (2015 - Oct 2026)
- Instrument: NQ (Nasdaq 100 Futures / CFDs)
- Setup: 15-minute 24h continuous, Long-Only 60 EMA / 180 EMA bullish crossover.
- Execution: Next-bar open, SL = max(2.0 * Wilder ATR(14), 5.0 pts), 0.50 pt NQ friction + gap check.
- Risk/Reward: Strict 1:10.0 R target.
- Risk Allocation: 0.15% ($150 on $100k account) in Zero-Blowout Core.
- Audited 2015-2026: 684 trades, 13.3% WR, +286.2 R, PF 1.46 (t = +2.90).
"""

def get_dhairya_ema_parameters():
    return {
        'asset': 'NQ',
        'timeframe': '15m (24h continuous)',
        'direction': 'long_only',
        'fast_ema': 60,
        'slow_ema': 180,
        'risk_weight': 0.0015,
        'target_rr': 10.0,
        'friction_pts': 0.50,
        'win_rate': 0.133,
        'profit_factor': 1.46,
    }
