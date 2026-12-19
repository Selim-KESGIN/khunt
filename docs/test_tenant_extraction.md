# test_tenant_extraction.py
**Path:** `/home/gm/_rag_system_pro/tests/test_tenant_extraction.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `api.api_dependencies.get_current_tenant`
- `fastapi.HTTPException`
- `pytest`

## Functions

### `test_tenant_extraction_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_extraction.py` |
| **Line** | 6–9 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_extraction_default():
```

Test that default tenant is returned when no header is provided.

**Calls:** `get_current_tenant()`

**Imports:** `pytest`, `api.api_dependencies.get_current_tenant`, `fastapi.HTTPException`


### `test_tenant_extraction_valid()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_extraction.py` |
| **Line** | 11–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_extraction_valid():
```

Test that valid tenant ID is processed correctly (stripped, lowered).

**Calls:** `get_current_tenant()`

**Imports:** `pytest`, `api.api_dependencies.get_current_tenant`, `fastapi.HTTPException`


### `test_tenant_extraction_invalid()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_extraction.py` |
| **Line** | 17–26 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_extraction_invalid():
```

Test that invalid tenant ID raises HTTP 400.

**Calls:** `get_current_tenant()`, `raises()`

**Imports:** `pytest`, `api.api_dependencies.get_current_tenant`, `fastapi.HTTPException`

