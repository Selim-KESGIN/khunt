# test_ltr_feedback.py
**Path:** `/home/gm/_rag_system_pro/tests/test_ltr_feedback.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `feedback.ltr_trainer.LTRTrainer`
- `os`

## Functions

### `test_extract_features()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ltr_feedback.py` |
| **Line** | 6–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_extract_features():
```

**Calls:** `_extract_features()`, `LTRTrainer()`, `len()`

**Imports:** `os`, `feedback.ltr_trainer.LTRTrainer`


### `test_train_lambdamart()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ltr_feedback.py` |
| **Line** | 22–37 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_train_lambdamart(tmp_path):
```

**Calls:** `exists()`, `LTRTrainer()`, `train_lambdamart()`, `join()`

**Imports:** `os`, `feedback.ltr_trainer.LTRTrainer`

