# test_fine_tuner.py
**Path:** `/home/gm/_rag_system_pro/tests/test_fine_tuner.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `feedback.fine_tune_data.FineTuneDataBuilder`
- `feedback.fine_tuner.BGEFineTuner`
- `json`
- `os`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fine_tuner.py` |
| **Line** | 11–17 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `json`, `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.fine_tune_data.FineTuneDataBuilder`, `feedback.fine_tuner.BGEFineTuner`


### `test_data_builder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fine_tuner.py` |
| **Line** | 19–37 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_data_builder(mock_db, tmp_path):
```

**Calls:** `FineTuneDataBuilder()`, `loads()`, `str()`, `build_contrastive_dataset()`, `exists()`, `open()`, `readline()`

**Imports:** `json`, `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.fine_tune_data.FineTuneDataBuilder`, `feedback.fine_tuner.BGEFineTuner`


### `test_fine_tuner()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fine_tuner.py` |
| **Line** | 39–49 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fine_tuner(tmp_path):
```

**Calls:** `write()`, `str()`, `join()`, `exists()`, `open()`, `BGEFineTuner()`, `train()`

**Imports:** `json`, `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.fine_tune_data.FineTuneDataBuilder`, `feedback.fine_tuner.BGEFineTuner`

