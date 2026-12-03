"""
Engine 9: Gold (XAUUSD) 1H Trend-Filtered Bollinger Band Snap-Back Mean Reversion (2015 - Nov 2026)
- Instrument: XAUUSD (1m resampled to 1h, 24h continuous)
- Indicators: Bollinger Band(30, 1.75), SMA(200), Wilder ATR(14)
- Setup: 1-hour Both Directions (Long + Short snap-back inside bands with macro trend filter):
    - Long:  Close[i-2] < BB_Lower[i-2] AND Close[i-1] >= BB_Lower[i-1] AND Close[i-1] > SMA200[i-1]
    - Short: Close[i-2] > BB_Upper[i-2] AND Close[i-1] <= BB_Upper[i-1] AND Close[i-1] < SMA200[i-1]
- Execution: Next-bar open[i], SL = max(3.0 * Wilder ATR(14)[i-1], $2.00),
  fixed capped TP = 1:3.0 R (300-bar max hold).
- Friction: $0.30/oz round-turn base ($0.60/oz stressed) + opening gap slippage.
- Plateau Validation: 26/49 (53.1%) cells in Length 10-50 x StdDev 1.5-3.0 stay 3-way green across
  IS (2015-20), Blind OOS1 (2021-24), and Forward (2025-26) (Med PF 1.18); centered 3x3 block has 7/9 green cells.
- Risk Allocation: 0.15% ($150 on $100k account) Uniform-Weight in 10-Engine Config E.
- Audited 2015-2026: 554 trades, 31.0% WR, +92.1 R, PF 1.23 (IS 1.09 / OOS1 1.37 / Fwd 1.46, Stressed +78.0 R).
"""


def get_xau_1h_bb_sma200_mr_parameters():
    return {
        'asset': 'XAUUSD',
        'timeframe': '1h (24h continuous)',
        'direction': 'both',
        'bb_length': 30,
        'bb_std': 1.75,
        'trend_sma_period': 200,
        'atr_period': 14,
        'sl_atr_mult': 3.0,
        'target_rr': 3.0,
        'risk_weight': 0.0015,
        'friction_pts': 0.30,
        'stressed_friction_pts': 0.60,
        'min_risk_pts': 2.0,
        'max_hold_bars': 300,
        'profit_factor': 1.23,
    }
