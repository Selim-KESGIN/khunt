# test_role_tagging.py
**Path:** `/home/gm/_rag_system_pro/tests/test_role_tagging.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.entity_disambiguation.CaseSegmentedMemory`

## Functions

### `test_role_extraction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_role_tagging.py` |
| **Line** | 4–11 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_role_extraction():
```

**Calls:** `role_tagging()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`


### `test_same_entity_different_roles()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_role_tagging.py` |
| **Line** | 13–24 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_same_entity_different_roles():
```

**Calls:** `role_tagging()`, `add_entity()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`


### `test_context_window_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_role_tagging.py` |
| **Line** | 26–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_context_window_limit():
```

**Calls:** `len()`, `get_case_entities()`, `add_entity()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`

