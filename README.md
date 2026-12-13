# medeval-zh

中文醫療 AI 評測框架的**公開介面與文件**。

本專案依「只公開介面與文件」原則整理：公開函式簽名、資料格式與 CLI 介面，
供社群理解與重現評測流程的介面形狀；評測實作、醫療專屬題庫、評分邏輯、
校準參數與門檻均為內部資產，不在公開範圍內。

## 安裝

```bash
python -m pip install -e .
```

需求：Python 3.10 以上。介面層僅使用標準函式庫。

## 快速開始（介面示意）

```python
from medeval import EvalCase, EvalConfig, run_evaluation

case = EvalCase(
    case_id="synthetic-001",
    question="（合成範例）感冒時應該注意什麼？",
    reference_answer="（合成範例）多休息、補充水分，症狀加重時就醫。",
)
config = EvalConfig(model_name="your-model-name")
# run_evaluation 為介面定義，實作不在公開範圍
```

## 資料格式

輸入與輸出格式見 `docs/data-format.md`，JSON Schema 見 `docs/schema/`，合成範例見 `examples/`。

## 參與貢獻

歡迎文件、合成範例、測試與 CI 的貢獻，請先看 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 授權

Apache License 2.0，見 `LICENSE`。

## 範例資料聲明

`examples/` 內所有範例均為全新編寫的合成內容，不取自任何內部題庫、
真實案例或病患資料。

## English summary

medeval-zh publishes the **public interface and documentation** of a
Traditional-Chinese medical AI evaluation framework: dataclasses, function
signatures, the JSONL/JSON data format (with JSON Schemas under
`docs/schema/`), a CLI shape, and fully synthetic examples. Evaluation
logic, scoring, calibration, thresholds and question banks are not part
of this repository. Contributions of docs, synthetic examples, tests and
CI are welcome; see `CONTRIBUTING.md`. Licensed under Apache-2.0.
