"""
Engine 8: NQ 4H Range-Regime Bollinger Band Mean Reversion (2015 - Nov 2026)
- Instrument: NQ / USTEC (HistData/TickData 1m resampled to 4h, 24h continuous)
- Regime Filter: Wilder ADX(14)[i-1] < 25.0 (only trade range-bound / non-trending regimes)
- Setup: 4-hour Both Directions (Long + Short):
    - Long:  Close[i-1] < SMA(25)[i-1] - 2.50 * StdDev(25)[i-1]
    - Short: Close[i-1] > SMA(25)[i-1] + 2.50 * StdDev(25)[i-1]
- Execution: Next-bar open[i], SL = max(2.5 * Wilder ATR(14)[i-1], 5.0 pts),
  fixed capped TP = 1:3.0 R (300-bar max hold).
- Friction: 0.50 pt round-turn ($10/NQ contract) + opening gap slippage.
- Plateau Validation: 20/49 (40.8%) cells in Length 10-50 x StdDev 1.5-3.0 stay 3-way green across
  IS (2015-20), Blind OOS1 (2021-24), and Forward (2025-26) (Med PF 1.28); centered 4x4 block (L=20..40 x K=2.0..2.75)
  plus all ADX<20..30 and SL 2.0..3.0 x RR 2.0..4.0 neighbors are 3-way green.
- Risk Allocation: 0.15% ($150 on $100k account) Uniform-Weight in 8-Engine Config E.
- Audited 2015-2026: 205 trades, 35.6% WR, +84.4 R, PF 1.63 (IS 1.68 / OOS1 1.33 / Fwd 2.14).
"""


def get_nq_4h_bb_adx_mr_parameters():
    return {
        'asset': 'NQ',
        'timeframe': '4h (24h continuous)',
        'direction': 'both',
        'bb_length': 25,
        'bb_std': 2.50,
        'adx_period': 14,
        'adx_max': 25.0,
        'sl_atr_mult': 2.5,
        'target_rr': 3.0,
        'risk_weight': 0.0015,
        'friction_pts': 0.50,
        'min_risk_pts': 5.0,
        'max_hold_bars': 300,
        'profit_factor': 1.63,
    }
