# ltr_trainer.py
**Path:** `/home/gm/_rag_system_pro/feedback/ltr_trainer.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `logging`
- `os`
- `typing.Any`

## Class: `LTRTrainer`

**Methods:** 3

### `LTRTrainer.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/ltr_trainer.py` |
| **Line** | 14–15 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, model_save_path: str = "models/ltr_model.json") -> None:
```

**Imports:** `logging`, `os`, `typing.Any`


### `LTRTrainer._extract_features()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/ltr_trainer.py` |
| **Line** | 17–47 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_extract_features()`, `train_lambdamart()` |

**Signature:**
```python
def _extract_features(self, feedback_item: dict[str, Any]) -> tuple[list[float], float]:
```

Gelen feedback icerisinden model icin [Feature Vector] ve [Label] cikarir.

**Calls:** `isinstance()`, `len()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`


### `LTRTrainer.train_lambdamart()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/ltr_trainer.py` |
| **Line** | 49–81 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_train_lambdamart()` |

**Signature:**
```python
def train_lambdamart(self, feedback_data: list[dict[str, Any]]) -> bool:
```

Toplanan veri uzerinde LightGBM / XGBoost ranking algoritmasini egitir.

**Calls:** `_extract_features()`, `write()`, `open()`, `error()`, `append()`, `len()`, `dirname()`, `makedirs()`, `info()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`

