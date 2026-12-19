# test_case_segmentation.py
**Path:** `/home/gm/_rag_system_pro/tests/test_case_segmentation.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.entity_disambiguation.CaseSegmentedMemory`

## Functions

### `test_case_isolation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_case_segmentation.py` |
| **Line** | 4–16 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_case_isolation():
```

**Calls:** `len()`, `get_case_entities()`, `add_entity()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`


### `test_entity_type_tagging()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_case_segmentation.py` |
| **Line** | 18–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_entity_type_tagging():
```

**Calls:** `add_entity()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`


### `test_shared_entities()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_case_segmentation.py` |
| **Line** | 25–34 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_shared_entities():
```

**Calls:** `get_case_entities()`, `add_entity()`, `CaseSegmentedMemory()`

**Imports:** `memory.entity_disambiguation.CaseSegmentedMemory`

