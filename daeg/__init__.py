"""
Copyright (c) 2026 Pavlov Kirill Leonidovich <itorusat@gmail.com>
All rights reserved. Proprietary and confidential.
Unauthorized use, copying or distribution is strictly prohibited.
See LICENSE file for details.

DAEG RESONANT — синтез DAEG HYBRID + DAEG PURE + резонансное ядро сходства.

Экспортирует:
    ResonantDAEG      — drop-in замена AdamWithDAEGModulation с ядром по входу
    ResonantDAEGPure  — модулятор градиентов DAEG PURE с ядром по входу
    DAEGMemory        — расширенная живая память с методом kernel()
"""

from daeg.resonant       import ResonantDAEG
from daeg.resonant_pure  import ResonantDAEGPure
from daeg.memory         import DAEGMemory
from daeg.hybrid         import AdamWithDAEGModulation, HybridLRScheduler
from daeg.core           import DAEGOptimizer
from daeg.configs        import CONFIG_DEFAULT, CONFIG_MASTER
from daeg._constants     import PHI, PHI_INV, PHI_SQ

__version__ = "0.1.0"
__author__  = "Павлов Кирилл Леонидович"

__all__ = [
    "ResonantDAEG",
    "ResonantDAEGPure",
    "DAEGMemory",
    "AdamWithDAEGModulation",
    "HybridLRScheduler",
    "DAEGOptimizer",
    "CONFIG_DEFAULT",
    "CONFIG_MASTER",
    "PHI",
    "PHI_INV",
    "PHI_SQ",
]
