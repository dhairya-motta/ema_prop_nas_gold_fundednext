"""
Engine 7: EURUSD 1h 30/50 EMA 4RR Bidirectional Trend Engine (2015 - Nov 2026)
- Instrument: EURUSD (HistData EST->UTC shifted 1m resampled to 1h)
- Setup: 1-hour 24h continuous, Both Directions (Long + Short) 30 EMA / 50 EMA crossover.
- Execution: Next-bar open, SL = max(2.0 * Wilder ATR(14), 3.0 pips / 0.00030), pure TP/SL (zero max_hold).
- Cost Model: 1.0 pip round-turn (0.3p raw spread + 0.7p $7/lot comm) + overnight swaps (-0.70p/nt Long, -0.10p/nt Short, 3x Wed).
- Risk/Reward: Strict 1:4.0 R gross target (~1:3.87 R net after swaps/comm).
- Plateau Validation: 12/12 cells in Fast 25-35 x Slow 40-80 @ 4R win in Full (100%), IS (100%), OOS1 (100%), and 10/12 (83%) Forward;
  30/30 nearby jitters remain net profitable after full spread + $7/lot comm + triple-Wednesday swaps.
- Risk Allocation: 0.15% ($150 on $100k account) Uniform-EMA weight in 7-Engine Config E.
- Audited 2015-2026 (Net of Spread + Comm + Swaps): 751 trades, +94.46 R, PF 1.16 (Gross +151.0R / PF 1.26; Comm-only +124.3R / PF 1.21).
"""


def get_eurusd_1h_ema_parameters():
    return {
        'asset': 'EURUSD',
        'timeframe': '1h (24h continuous)',
        'direction': 'both',
        'fast_ema': 30,
        'slow_ema': 50,
        'risk_weight': 0.0015,
        'target_rr': 4.0,
        'friction_pips': 1.0,
        'swap_pips_long': 0.70,
        'swap_pips_short': 0.10,
        'min_risk_pts': 0.00030,
        'max_hold': None,
        'profit_factor_net': 1.16,
    }
