# ragas_eval.py
**Path:** `/home/gm/_rag_system_pro/evaluation/ragas_eval.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 2

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`
- `datasets.Dataset`
- `json`
- `logging`
- `os`
- `rag_chain.RAGChain`
- `ragas.evaluate`
- `ragas.metrics.answer_relevancy`
- `ragas.metrics.context_precision`
- `ragas.metrics.context_recall`
- `ragas.metrics.faithfulness`
- `re`
- `time`

## Functions

### `run_evaluation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/ragas_eval.py` |
| **Line** | 81–178 |
| **Type** | function |
| **Complexity** | 11 ⚠️ |

**Signature:**
```python
def run_evaluation() -> dict:
```

10 sorguyu RAG pipeline'dan gecir, metrikleri hesapla.

**Calls:** `evaluate()`, `run()`, `sum()`, `to_pandas()`, `mean()`, `append()`, `time()`, `len()`, `print()`, `RAGChain()`

**Imports:** `json`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `re`, `rag_chain.RAGChain`


## Class: `EvalSample`

**Methods:** 0
