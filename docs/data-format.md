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
