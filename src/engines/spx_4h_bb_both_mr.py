"""
Engine 10: S&P 500 (SPX500) 4H Bollinger Band Snap-Back Mean Reversion (2015 - Nov 2026)
- Instrument: SPX500 / US500 (1m resampled to 4h, 24h continuous)
- Indicators: Bollinger Band(30, 2.50), Wilder ATR(14)
- Setup: 4-hour Both Directions (Long + Short band snap-back):
    - Long:  Close[i-2] < BB_Lower[i-2] AND Close[i-1] >= BB_Lower[i-1]
    - Short: Close[i-2] > BB_Upper[i-2] AND Close[i-1] <= BB_Upper[i-1]
- Execution: Next-bar open[i], SL = max(2.5 * Wilder ATR(14)[i-1], 2.0 pts),
  fixed capped TP = 1:2.0 R (300-bar max hold).
- Friction: 0.60 pt round-turn base (1.00 pt stressed) + opening gap slippage.
- Plateau Validation: 13/49 (26.5%) cells in Length 10-50 x StdDev 1.5-3.0 stay 3-way green across
  IS (2015-20), Blind OOS1 (2021-24), and Forward (2025-26); centered 3x3 block has 7/9 green cells.
- Risk Allocation: 0.15% ($150 on $100k account) Uniform-Weight in 10-Engine Config E (Corr +0.02 vs 8-Engine).
- Audited 2015-2026: 317 trades, 38.2% WR, +39.6 R, PF 1.20 (IS 1.22 / OOS1 1.08 / Fwd 1.40, Stressed +35.9 R).
"""


def get_spx_4h_bb_both_mr_parameters():
    return {
        'asset': 'SPX',
        'timeframe': '4h (24h continuous)',
        'direction': 'both',
        'bb_length': 30,
        'bb_std': 2.50,
        'atr_period': 14,
        'sl_atr_mult': 2.5,
        'target_rr': 2.0,
        'risk_weight': 0.0015,
        'friction_pts': 0.60,
        'stressed_friction_pts': 1.00,
        'min_risk_pts': 2.0,
        'max_hold_bars': 300,
        'profit_factor': 1.20,
    }
