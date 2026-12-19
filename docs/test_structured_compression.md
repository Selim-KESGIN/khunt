# test_structured_compression.py
**Path:** `/home/gm/_rag_system_pro/tests/test_structured_compression.py`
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
| **File** | `/home/gm/_rag_system_pro/tests/test_structured_compression.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`


### `test_fact_extraction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_structured_compression.py` |
| **Line** | 14–22 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fact_extraction(mock_llm):
```

**Calls:** `StructuredCompressor()`, `extract_facts()`, `len()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`


### `test_extraction_fail_safe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_structured_compression.py` |
| **Line** | 24–29 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_extraction_fail_safe(mock_llm):
```

**Calls:** `StructuredCompressor()`, `extract_facts()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.compression.StructuredCompressor`

