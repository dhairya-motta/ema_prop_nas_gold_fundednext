"""
Engine 5: SPX500 4h 25/50 EMA 6RR Trend Anchor (2015 - Nov 2026)
- Instrument: SPX500 (spxusd continuous 1m resampled to 4h)
- Setup: 4-hour 24h continuous, Long-Only 25 EMA / 50 EMA bullish crossover.
- Execution: Next-bar open, SL = max(2.0 * Wilder ATR(14), 2.0 pts), 0.60 pt SPX friction, capped limit TP, 15-day max hold.
- Risk/Reward: Strict 1:6.0 R target.
- Blind Plateau Validation: Fast 20-35 x Slow 40-60 @ 4-6R (100% IS, 100% Blind OOS1, 75.0% Blind 2025-26 Fwd).
- Risk Allocation: 0.15% ($150 on $100k account) in Config E Uniform-EMA.
- Audited 2015-2026: 142 trades, 38.73% WR, +68.80 R, PF 1.78, Sharpe 0.78 (t = +2.69).
"""

def get_spx_4h_ema_parameters():
    return {
        'asset': 'SPX',
        'timeframe': '4h (24h continuous)',
        'direction': 'long_only',
        'fast_ema': 25,
        'slow_ema': 50,
        'risk_weight': 0.0015,
        'target_rr': 6.0,
        'friction_pts': 0.60,
        'min_risk_pts': 2.0,
        'win_rate': 0.3873,
        'profit_factor': 1.78,
        'sharpe': 0.78,
    }
