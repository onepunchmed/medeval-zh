"""介面形狀測試（合成範例，僅驗證公開介面）。"""

import json
from pathlib import Path

from medeval import EvalCase, EvalConfig
from medeval.cli import build_parser

ROOT = Path(__file__).resolve().parents[1]


def test_dataclass_shapes():
    case = EvalCase(case_id="synthetic-001", question="q", reference_answer="a")
    config = EvalConfig(model_name="demo")
    assert case.metadata == {}
    assert config.language == "zh-Hant"


def test_synthetic_examples_parse():
    lines = (ROOT / "examples" / "synthetic_cases.jsonl").read_text(
        encoding="utf-8"
    ).splitlines()
    cases = [json.loads(line) for line in lines if line.strip()]
    assert len(cases) == 2
    assert all(c["metadata"]["source"] == "synthetic" for c in cases)


def test_cli_parser_shape():
    args = build_parser().parse_args(
        ["--cases", "cases.jsonl", "--model", "demo"]
    )
    assert args.output == "report.json"
