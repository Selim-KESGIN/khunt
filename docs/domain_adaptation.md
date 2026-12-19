# domain_adaptation.py
**Path:** `/home/gm/_rag_system_pro/domain_adaptation.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `argparse.ArgumentParser`
- `config.get_config`
- `logging`
- `os`
- `psycopg2`
- `re`
- `sentence_transformers.SentenceTransformer`
- `sentence_transformers.sentence_transformer.datasets.DenoisingAutoEncoderDataset`
- `sentence_transformers.sentence_transformer.losses.DenoisingAutoEncoderLoss`
- `sqlite3`
- `sys`
- `time`
- `torch`
- `torch.utils.data.DataLoader`
- `typing.Iterator`

## Functions

### `_load_whitelist()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/domain_adaptation.py` |
| **Line** | 38–42 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `train_tsdae()` |

**Signature:**
```python
def _load_whitelist(db_path: str) -> frozenset:
```

**Calls:** `execute()`, `close()`, `connect()`, `lower()`, `frozenset()`

**Imports:** `logging`, `os`, `re`, `sqlite3`, `sys`, `time`, `argparse.ArgumentParser`, `typing.Iterator`


### `_pg_text_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/domain_adaptation.py` |
| **Line** | 62–86 |
| **Type** | function |
| **Complexity** | 6  |
| **Called by** | `train_tsdae()` |

**Signature:**
```python
def _pg_text_stream(cfg) -> Iterator[str]:
```

Server-side cursor ile PostgreSQL'den metin akitir.

**Calls:** `execute()`, `close()`, `cursor()`, `connect()`, `len()`, `warning()`

**Imports:** `logging`, `os`, `re`, `sqlite3`, `sys`, `time`, `argparse.ArgumentParser`, `typing.Iterator`


### `_sentence_filter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/domain_adaptation.py` |
| **Line** | 97–118 |
| **Type** | function |
| **Complexity** | 9 ⚠️ |
| **Called by** | `train_tsdae()` |

**Signature:**
```python
def _sentence_filter(text_stream: Iterator[str], whitelist: frozenset,
```

**Calls:** `group()`, `sum()`, `len()`, `lower()`, `split()`, `findall()`, `strip()`, `sub()`

**Imports:** `logging`, `os`, `re`, `sqlite3`, `sys`, `time`, `argparse.ArgumentParser`, `typing.Iterator`


### `train_tsdae()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/domain_adaptation.py` |
| **Line** | 123–189 |
| **Type** | function |
| **Complexity** | 5  |
| **Called by** | `main()` |

**Signature:**
```python
def train_tsdae(
```

BGE-M3 modeline TSDAE ile hukuk domain adaptasyonu uygular.

Args:
    model_path: BGE-M3 model yolu. None ise config'ten alinir.
    output_dir: Adapte edilmis modelin kaydedilecegi dizin.
    epochs: Egitim epoch sayisi.
    batch_size: Batch buyuklugu.
    sentence_limit: En fazla kac cumle ile egitim yapilacagi.
    dict_db: Beyaz liste SQLite veritabani yolu.

Returns:
    Kaydedilen model dizini.

**Calls:** `min()`, `memory_allocated()`, `DenoisingAutoEncoderLoss()`, `fit()`, `is_available()`, `get_config()`, `DenoisingAutoEncoderDataset()`, `_pg_text_stream()`, `SentenceTransformer()`, `time()`

**Imports:** `logging`, `os`, `re`, `sqlite3`, `sys`, `time`, `argparse.ArgumentParser`, `typing.Iterator`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/domain_adaptation.py` |
| **Line** | 194–213 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def main() -> None:
```

**Calls:** `basicConfig()`, `add_argument()`, `train_tsdae()`, `parse_args()`, `ArgumentParser()`

**Imports:** `logging`, `os`, `re`, `sqlite3`, `sys`, `time`, `argparse.ArgumentParser`, `typing.Iterator`

