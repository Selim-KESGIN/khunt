# test_faz9_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz9_integration.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `memory.compression.StructuredCompressor`
- `memory.hallucination_guard.HallucinationGuard`
- `memory.session_manager.SemanticSessionManager`
- `memory.write_policy.MemoryWriteScorer`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz9_integration.py` |
| **Line** | 11–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`, `memory.hallucination_guard.HallucinationGuard`, `memory.session_manager.SemanticSessionManager`, `memory.write_policy.MemoryWriteScorer`


### `test_full_memory_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz9_integration.py` |
| **Line** | 17–68 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_full_memory_pipeline(mock_llm):
```

Uctan uca (End-to-end) Hafiza Hatti Testi.
Ekleme -> Sıkıştırma -> Halüsinasyon Koruma -> Sessioning

**Calls:** `archive_session()`, `MemoryWriteScorer()`, `StructuredCompressor()`, `update_activity()`, `calculate_write_score()`, `check_read_hallucination()`, `check_triggers()`, `SemanticSessionManager()`, `check_write_hallucination()`, `recursive_summarize()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`, `memory.hallucination_guard.HallucinationGuard`, `memory.session_manager.SemanticSessionManager`, `memory.write_policy.MemoryWriteScorer`

