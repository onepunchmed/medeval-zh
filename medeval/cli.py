"""CLI 介面定義（嚴格版：只介面，無實作）。"""

from __future__ import annotations

import argparse
from typing import Optional, Sequence


def build_parser() -> argparse.ArgumentParser:
    """定義 CLI 參數形狀；執行邏輯不在公開範圍。"""
    parser = argparse.ArgumentParser(
        prog="medeval",
        description="Chinese medical AI evaluation interface (draft).",
    )
    parser.add_argument("--cases", required=True, help="path to cases JSONL file")
    parser.add_argument("--model", required=True, help="model name to evaluate")
    parser.add_argument("--output", default="report.json", help="output report path")
    parser.add_argument("--language", default="zh-Hant", help="evaluation language")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """CLI 入口介面（實作未公開）。"""
    build_parser().parse_args(argv)
    raise NotImplementedError("CLI implementation is not part of the public interface")


if __name__ == "__main__":
    raise SystemExit(main())
