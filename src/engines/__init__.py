from .gold_manipulation import get_gold_manipulation_parameters
from .dhairya_ema_10rr import get_dhairya_ema_parameters
from .gold_1h_ema import get_gold_1h_ema_parameters
from .dax_15m_ema import get_dax_15m_ema_parameters
from .spx_4h_ema import get_spx_4h_ema_parameters
from .jpx_30m_ema import get_jpx_30m_ema_parameters
from .eurusd_1h_ema import get_eurusd_1h_ema_parameters
from .nq_4h_bb_adx_mr import get_nq_4h_bb_adx_mr_parameters

__all__ = [
    'get_gold_manipulation_parameters',
    'get_dhairya_ema_parameters',
    'get_gold_1h_ema_parameters',
    'get_dax_15m_ema_parameters',
    'get_spx_4h_ema_parameters',
    'get_jpx_30m_ema_parameters',
    'get_eurusd_1h_ema_parameters',
    'get_nq_4h_bb_adx_mr_parameters',
]
