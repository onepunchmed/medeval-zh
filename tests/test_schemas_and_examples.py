"""JSON Schema 與合成範例的一致性測試（不需第三方套件）。"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "docs" / "schema"


def _rows(name):
    text = (ROOT / "examples" / name).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def test_schemas_are_valid_json():
    for path in SCHEMA_DIR.glob("*.schema.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["type"] == "object", path.name


def test_examples_follow_case_schema_and_rules():
    schema = json.loads((SCHEMA_DIR / "case.schema.json").read_text(encoding="utf-8"))
    seen = set()
    for name in ("synthetic_cases.jsonl", "synthetic_cases_more.jsonl"):
        for row in _rows(name):
            for field in schema["required"]:
                assert isinstance(row[field], str) and row[field].strip(), (name, field)
            assert row["case_id"].startswith("synthetic-")
            assert row["case_id"] not in seen
            seen.add(row["case_id"])
            assert row["metadata"]["source"] == "synthetic"
            assert row["question"].startswith("（合成範例）")
            assert row["reference_answer"].startswith("（合成範例）")


def test_example_output_has_result_fields():
    schema = json.loads((SCHEMA_DIR / "result.schema.json").read_text(encoding="utf-8"))
    data = json.loads((ROOT / "examples" / "example_output.json").read_text(encoding="utf-8"))
    for field in schema["required"]:
        assert field in data
