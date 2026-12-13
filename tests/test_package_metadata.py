"""套件中繼資料一致性測試。"""

import re
from pathlib import Path

import medeval

ROOT = Path(__file__).resolve().parents[1]


def test_version_matches_pyproject():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version\s*=\s*"([^"]+)"', text, re.MULTILINE)
    assert match is not None
    assert medeval.__version__ == match.group(1)


def test_public_api_exports_exist():
    for name in medeval.__all__:
        assert hasattr(medeval, name), name
