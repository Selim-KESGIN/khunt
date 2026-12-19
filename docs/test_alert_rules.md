# test_alert_rules.py
**Path:** `/home/gm/_rag_system_pro/tests/test_alert_rules.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `os`
- `yaml`

## Functions

### `test_alerts_yaml_validity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_alert_rules.py` |
| **Line** | 6–50 |
| **Type** | function |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def test_alerts_yaml_validity():
```

**Calls:** `safe_load()`, `join()`, `get()`, `exists()`, `open()`, `len()`, `dirname()`

**Imports:** `os`, `yaml`


### `test_alertmanager_yaml_validity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_alert_rules.py` |
| **Line** | 52–64 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_alertmanager_yaml_validity():
```

**Calls:** `safe_load()`, `join()`, `exists()`, `open()`, `dirname()`

**Imports:** `os`, `yaml`

