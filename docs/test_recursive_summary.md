# test_recursive_summary.py
**Path:** `/home/gm/_rag_system_pro/tests/test_recursive_summary.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.compression.StructuredCompressor`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_recursive_summary.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`


### `test_trigger_threshold()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_recursive_summary.py` |
| **Line** | 14–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_trigger_threshold():
```

**Calls:** `StructuredCompressor()`, `recursive_summarize()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`


### `test_loss_prevention()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_recursive_summary.py` |
| **Line** | 29–43 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_loss_prevention(mock_llm):
```

**Calls:** `StructuredCompressor()`, `recursive_summarize()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`

