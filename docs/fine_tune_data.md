# fine_tune_data.py
**Path:** `/home/gm/_rag_system_pro/feedback/fine_tune_data.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `config.get_config`
- `json`
- `logging`
- `os`
- `psycopg2`
- `typing.Any`

## Class: `FineTuneDataBuilder`

**Methods:** 3

### `FineTuneDataBuilder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/fine_tune_data.py` |
| **Line** | 18–21 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, output_dir: str = "data/fine_tuning") -> None:
```

**Calls:** `makedirs()`, `exists()`

**Imports:** `json`, `logging`, `os`, `typing.Any`, `psycopg2`, `config.get_config`


### `FineTuneDataBuilder.fetch_feedback_data()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/fine_tune_data.py` |
| **Line** | 23–49 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `build_contrastive_dataset()` |

**Signature:**
```python
def fetch_feedback_data(self) -> list[dict[str, Any]]:
```

Veritabanindan islenmemis geribildirimleri ceker.

**Calls:** `execute()`, `loads()`, `fetchall()`, `cursor()`, `error()`, `get_config()`, `connect()`, `isinstance()`, `append()`

**Imports:** `json`, `logging`, `os`, `typing.Any`, `psycopg2`, `config.get_config`


### `FineTuneDataBuilder.build_contrastive_dataset()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/fine_tune_data.py` |
| **Line** | 51–91 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `test_data_builder()` |

**Signature:**
```python
def build_contrastive_dataset(self) -> str:
```

Verileri BGE InfoNCE formatinda JSONL dosyasina yazar.
Format: {"query": "...", "pos": ["doc_text"], "neg": ["doc_text"]}

**Calls:** `extend()`, `write()`, `join()`, `fetch_feedback_data()`, `get()`, `open()`, `items()`, `dumps()`, `info()`

**Imports:** `json`, `logging`, `os`, `typing.Any`, `psycopg2`, `config.get_config`

