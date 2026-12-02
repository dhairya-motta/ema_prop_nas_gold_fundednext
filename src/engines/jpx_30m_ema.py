"""
Engine 6: Nikkei 225 (JPXJPY) 30m 5/15 EMA 10RR Trend Engine (2015 - Nov 2026)
- Instrument: JPXJPY / NI225 / JP225 (HistData EST->UTC shifted 1m resampled to 30m)
- Setup: 30-minute 24h continuous, Long-Only 5 EMA / 15 EMA bullish crossover.
- Execution: Next-bar open, SL = max(2.0 * Wilder ATR(14), 20.0 pts), 10.0 pt JPX friction + gap check.
- Risk/Reward: Pure uncapped 1:10.0 R target or SL exit only (zero time-stops / zero max_hold).
- Plateau Validation: 100% 3x3 neighbors profitable across Full, IS (2015-20), OOS1 (2021-24), and Forward (2025-26).
- Risk Allocation: 0.15% ($150 on $100k account) Uniform-EMA weight in 6-Engine Config E.
- Audited 2015-2026: 648 trades, 12.65% WR, +187.76 R, PF 1.30, Sharpe 0.58.
"""


def get_jpx_30m_ema_parameters():
    return {
        'asset': 'JPX',
        'timeframe': '30m (24h continuous)',
        'direction': 'long_only',
        'fast_ema': 5,
        'slow_ema': 15,
        'risk_weight': 0.0015,
        'target_rr': 10.0,
        'friction_pts': 10.0,
        'stressed_friction_pts': 20.0,
        'min_risk_pts': 20.0,
        'max_hold': None,
        'win_rate': 0.1265,
        'profit_factor': 1.30,
        'sharpe': 0.58,
    }
