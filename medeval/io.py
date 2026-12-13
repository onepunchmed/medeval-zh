"""資料格式的讀寫與檢查（公開層）。

只處理 `docs/data-format.md` 定義的 JSONL／JSON 形狀：讀入案例、
檢查必要欄位、把結果轉回可序列化的 dict。不含任何評分或評測邏輯。
"""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any, Iterable, Iterator, List, Mapping, Union

from .interfaces import EvalCase, EvalResult, MetricScore

PathLike = Union[str, Path]

_REQUIRED_CASE_FIELDS = ("case_id", "question", "reference_answer")


class CaseFormatError(ValueError):
    """案例資料不符合公開資料格式。"""

    def __init__(self, message: str, *, line_no: int | None = None) -> None:
        self.line_no = line_no
        prefix = f"line {line_no}: " if line_no is not None else ""
        super().__init__(prefix + message)


def case_from_dict(data: Mapping[str, Any]) -> EvalCase:
    """把一筆 dict 轉成 `EvalCase`，欄位缺漏或型別不對時丟 `CaseFormatError`。"""
    if not isinstance(data, Mapping):
        raise CaseFormatError(f"expected a JSON object, got {type(data).__name__}")
    for name in _REQUIRED_CASE_FIELDS:
        if name not in data:
            raise CaseFormatError(f"missing required field '{name}'")
        if not isinstance(data[name], str):
            raise CaseFormatError(f"field '{name}' must be a string")
        if not data[name].strip():
            raise CaseFormatError(f"field '{name}' must not be empty")
    metadata = data.get("metadata", {})
    if metadata is None:
        metadata = {}
    if not isinstance(metadata, Mapping):
        raise CaseFormatError("field 'metadata' must be an object")
    return EvalCase(
        case_id=data["case_id"],
        question=data["question"],
        reference_answer=data["reference_answer"],
        metadata=dict(metadata),
    )


def iter_cases(path: PathLike) -> Iterator[EvalCase]:
    """逐行讀取 UTF-8 JSONL 案例檔；空白行略過，錯誤訊息附行號。"""
    seen: set[str] = set()
    with open(path, encoding="utf-8-sig") as handle:
        for line_no, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                raw = json.loads(line)
            except json.JSONDecodeError as exc:
                raise CaseFormatError(f"invalid JSON ({exc.msg})", line_no=line_no) from exc
            try:
                case = case_from_dict(raw)
            except CaseFormatError as exc:
                raise CaseFormatError(str(exc), line_no=line_no) from exc
            if case.case_id in seen:
                raise CaseFormatError(
                    f"duplicate case_id '{case.case_id}'", line_no=line_no
                )
            seen.add(case.case_id)
            yield case


def load_cases(path: PathLike) -> List[EvalCase]:
    """讀取整個 JSONL 案例檔。"""
    return list(iter_cases(path))


def result_to_dict(result: EvalResult) -> dict:
    """把 `EvalResult` 轉成符合輸出格式的 dict。"""
    return {
        "case_id": result.case_id,
        "model_answer": result.model_answer,
        "scores": [
            {
                "metric_name": s.metric_name,
                "score": s.score,
                "details": dict(s.details),
            }
            for s in result.scores
        ],
    }


def result_from_dict(data: Mapping[str, Any]) -> EvalResult:
    """把輸出格式的 dict 轉回 `EvalResult`。"""
    scores = tuple(
        MetricScore(
            metric_name=item["metric_name"],
            score=float(item["score"]),
            details=dict(item.get("details") or {}),
        )
        for item in data.get("scores", [])
    )
    return EvalResult(
        case_id=data["case_id"], model_answer=data["model_answer"], scores=scores
    )


def write_results_jsonl(results: Iterable[EvalResult], path: PathLike) -> int:
    """把結果寫成 UTF-8 JSONL（不轉義中文），回傳寫入筆數。"""
    count = 0
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        for result in results:
            handle.write(json.dumps(result_to_dict(result), ensure_ascii=False))
            handle.write("\n")
            count += 1
    return count


def case_to_dict(case: EvalCase) -> dict:
    """把 `EvalCase` 轉回輸入格式的 dict。"""
    data = asdict(case)
    data["metadata"] = dict(case.metadata)
    return data
