# test_faz8_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz8_integration.py`
**Functions:** 3 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `agents.pipeline.LegalRAGPipeline`
- `dataclasses.dataclass`
- `llm_service.LLMResponse`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_search_engine()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz8_integration.py` |
| **Line** | 17–24 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_search_engine():
```

**Calls:** `MagicMock()`, `DummySearchResult()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agents.pipeline.LegalRAGPipeline`, `llm_service.LLMResponse`


### `mock_llm_service()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz8_integration.py` |
| **Line** | 27–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm_service():
```

**Calls:** `LLMResponse()`, `MagicMock()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agents.pipeline.LegalRAGPipeline`, `llm_service.LLMResponse`


### `test_full_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz8_integration.py` |
| **Line** | 45–60 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_full_pipeline(mock_search_engine, mock_llm_service):
```

**Calls:** `run()`, `LegalRAGPipeline()`, `patch()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agents.pipeline.LegalRAGPipeline`, `llm_service.LLMResponse`


## Class: `DummySearchResult`

**Methods:** 0
