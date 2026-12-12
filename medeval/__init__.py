"""medeval-zh 公開介面（草稿）。

僅定義資料格式與函式簽名；評測實作不在公開範圍。
"""

from .interfaces import (
    EvalCase,
    EvalConfig,
    EvalResult,
    MetricScore,
    run_evaluation,
    score_case,
    build_report,
)

__all__ = [
    "EvalCase",
    "EvalConfig",
    "EvalResult",
    "MetricScore",
    "run_evaluation",
    "score_case",
    "build_report",
]

__version__ = "0.0.1-draft"
