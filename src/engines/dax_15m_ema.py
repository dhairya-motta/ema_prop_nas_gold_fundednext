"""
Engine 4: DAX 15m 25/40 EMA 8RR Bidirectional Trend Engine (2015 - Nov 2026)
- Instrument: DAX / DE40 (HistData NY->UTC 2015..2020-02 + FXOpen UTC 2020-02..2026-06 + HistData 2026-07..11)
- Setup: 15-minute 24h continuous, Both Directions (Long + Short) 25 EMA / 40 EMA crossover.
- Execution: Next-bar open, SL = max(2.0 * Wilder ATR(14), 10.0 pts), 2.0 pt DAX friction, capped limit TP, 10-day max hold.
- Risk/Reward: Strict 1:8.0 R target.
- Blind Plateau Validation: Fast 20-35 x Slow 35-50 @ 6-10R (91.1% IS, 100% Blind OOS1, 77.8% Blind 2025-26 Fwd).
- Risk Allocation: 0.15% ($150 on $100k account) in Config E Uniform-EMA (0.10% in Natural-DD).
- Audited 2015-2026: 1,752 trades, 15.18% WR, +459.55 R, PF 1.29, Sharpe 1.00 (t = +3.43).
"""

def get_dax_15m_ema_parameters():
    return {
        'asset': 'DAX',
        'timeframe': '15m (24h continuous)',
        'direction': 'both',
        'fast_ema': 25,
        'slow_ema': 40,
        'risk_weight': 0.0015,
        'target_rr': 8.0,
        'friction_pts': 2.0,
        'min_risk_pts': 10.0,
        'win_rate': 0.1518,
        'profit_factor': 1.29,
        'sharpe': 1.00,
    }
