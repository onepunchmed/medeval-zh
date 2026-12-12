"""公開介面定義（嚴格版：只介面，無實作）。

本模組只保留函式簽名與資料格式。runner / metrics / report 的實作細節、
評分邏輯、題庫、校準與門檻均不在公開範圍，函式本體一律
raise NotImplementedError。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping, Optional, Sequence


@dataclass(frozen=True)
class EvalCase:
    """單一評測案例的公開資料格式。"""

    case_id: str
    question: str
    reference_answer: str
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class EvalConfig:
    """評測設定介面。預設值為通用示範值，非內部參數。"""

    model_name: str
    language: str = "zh-Hant"
    temperature: float = 0.0
    max_cases: Optional[int] = None


@dataclass(frozen=True)
class MetricScore:
    """單一指標分數的公開格式（指標定義不在公開範圍）。"""

    metric_name: str
    score: float
    details: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class EvalResult:
    """評測結果的公開格式。"""

    case_id: str
    model_answer: str
    scores: Sequence[MetricScore] = field(default_factory=tuple)


def run_evaluation(
    cases: Iterable[EvalCase],
    config: EvalConfig,
) -> Sequence[EvalResult]:
    """執行一批評測案例（介面定義，實作未公開）。"""
    raise NotImplementedError("implementation is not part of the public interface")


def score_case(case: EvalCase, model_answer: str) -> Sequence[MetricScore]:
    """對單一案例評分（介面定義，評分邏輯未公開）。"""
    raise NotImplementedError("scoring logic is not part of the public interface")


def build_report(results: Iterable[EvalResult]) -> Mapping[str, Any]:
    """彙整評測結果為報告資料（介面定義，實作未公開）。"""
    raise NotImplementedError("report implementation is not part of the public interface")
