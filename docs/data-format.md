# 資料格式（公開介面）

## 輸入：案例（JSONL，每行一筆）

```json
{"case_id": "synthetic-001", "question": "（合成範例）問題文字", "reference_answer": "（合成範例）參考答案", "metadata": {}}
```

| 欄位 | 型別 | 說明 |
|---|---|---|
| `case_id` | string | 案例識別碼 |
| `question` | string | 問題文字 |
| `reference_answer` | string | 參考答案 |
| `metadata` | object | 選填的附加資訊 |

## 輸出：結果（JSON）

```json
{"case_id": "synthetic-001", "model_answer": "模型回答", "scores": [{"metric_name": "example_metric", "score": 0.0, "details": {}}]}
```

| 欄位 | 型別 | 說明 |
|---|---|---|
| `case_id` | string | 對應案例識別碼 |
| `model_answer` | string | 模型回答 |
| `scores` | array | 指標分數清單；指標定義不在公開範圍 |

範例分數為示範值，不代表任何內部門檻或校準參數。

## 讀寫工具（`medeval.io`）

公開層附帶只處理格式的讀寫工具，不含任何評分邏輯：

```python
from medeval import load_cases, write_results_jsonl, CaseFormatError

try:
    cases = load_cases("examples/synthetic_cases.jsonl")
except CaseFormatError as err:
    print(err)  # 例如：line 3: missing required field 'question'
```

- `load_cases` / `iter_cases`：讀 UTF-8 JSONL（容許 BOM 與空白行），檢查必要欄位、
  字串型別、非空白、`metadata` 為物件、`case_id` 不重複；錯誤訊息附行號。
- `result_to_dict` / `result_from_dict`：結果與輸出格式互轉。
- `write_results_jsonl`：寫出 UTF-8 JSONL，中文不轉成 `\uXXXX`。
