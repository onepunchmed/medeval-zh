"""資料格式讀寫測試（只用合成資料）。"""

import json
from pathlib import Path

import pytest

from medeval import (
    CaseFormatError,
    EvalResult,
    MetricScore,
    case_from_dict,
    case_to_dict,
    load_cases,
    result_from_dict,
    result_to_dict,
    write_results_jsonl,
)

ROOT = Path(__file__).resolve().parents[1]


def _write(tmp_path, lines):
    path = tmp_path / "cases.jsonl"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_load_bundled_examples():
    cases = load_cases(ROOT / "examples" / "synthetic_cases.jsonl")
    assert [c.case_id for c in cases] == ["synthetic-001", "synthetic-002"]
    assert cases[0].question.startswith("（合成範例）")


def test_blank_lines_and_bom_are_tolerated(tmp_path):
    path = tmp_path / "bom.jsonl"
    row = {"case_id": "s-1", "question": "問", "reference_answer": "答"}
    path.write_bytes(
        b"\xef\xbb\xbf" + json.dumps(row, ensure_ascii=False).encode("utf-8") + b"\n\n"
    )
    assert len(load_cases(path)) == 1


@pytest.mark.parametrize(
    "row, message",
    [
        ({"question": "q", "reference_answer": "a"}, "missing required field 'case_id'"),
        ({"case_id": 1, "question": "q", "reference_answer": "a"}, "must be a string"),
        ({"case_id": "x", "question": " ", "reference_answer": "a"}, "must not be empty"),
        (
            {"case_id": "x", "question": "q", "reference_answer": "a", "metadata": []},
            "'metadata' must be an object",
        ),
    ],
)
def test_invalid_rows_report_line_number(tmp_path, row, message):
    ok = json.dumps({"case_id": "ok", "question": "q", "reference_answer": "a"})
    path = _write(tmp_path, [ok, json.dumps(row)])
    with pytest.raises(CaseFormatError) as info:
        load_cases(path)
    assert info.value.line_no == 2
    assert message in str(info.value)


def test_invalid_json_and_duplicates(tmp_path):
    with pytest.raises(CaseFormatError, match="line 1: invalid JSON"):
        load_cases(_write(tmp_path, ["{not json"]))
    row = json.dumps({"case_id": "dup", "question": "q", "reference_answer": "a"})
    with pytest.raises(CaseFormatError, match="duplicate case_id 'dup'"):
        load_cases(_write(tmp_path, [row, row]))


def test_null_metadata_becomes_empty():
    case = case_from_dict(
        {"case_id": "x", "question": "q", "reference_answer": "a", "metadata": None}
    )
    assert case.metadata == {}
    assert case_to_dict(case)["metadata"] == {}


def test_result_round_trip_keeps_chinese(tmp_path):
    result = EvalResult(
        case_id="synthetic-001",
        model_answer="（合成範例）多休息、補充水分。",
        scores=(MetricScore("example_metric", 0.0, {"note": "示範值"}),),
    )
    assert result_from_dict(result_to_dict(result)) == result
    out = tmp_path / "results.jsonl"
    assert write_results_jsonl([result], out) == 1
    text = out.read_text(encoding="utf-8")
    assert "合成範例" in text and "\\u" not in text


def test_example_output_matches_result_format():
    data = json.loads(
        (ROOT / "examples" / "example_output.json").read_text(encoding="utf-8")
    )
    assert result_to_dict(result_from_dict(data)) == data
