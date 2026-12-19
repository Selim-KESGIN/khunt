# fine_tuner.py
**Path:** `/home/gm/_rag_system_pro/feedback/fine_tuner.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `logging`
- `os`
- `time`

## Class: `BGEFineTuner`

**Methods:** 2

### `BGEFineTuner.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/fine_tuner.py` |
| **Line** | 13–33 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, model_name: str = "BAAI/bge-m3", output_dir: str = "models/bge_finetuned") -> None:
```

**Imports:** `logging`, `time`, `os`


### `BGEFineTuner.train()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/fine_tuner.py` |
| **Line** | 35–68 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_fine_tuner()` |

**Signature:**
```python
def train(self, data_file: str) -> bool:
```

Fine-tuning islemini baslatir.

**Calls:** `write()`, `join()`, `open()`, `error()`, `range()`, `makedirs()`, `sleep()`, `info()`

**Imports:** `logging`, `time`, `os`

