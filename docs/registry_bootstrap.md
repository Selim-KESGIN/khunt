# registry_bootstrap.py
**Path:** `/home/gm/_rag_system_pro/connectors/registry_bootstrap.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `config.get_config`
- `json`
- `logging`
- `psycopg2`

## Functions

### `bootstrap_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/registry_bootstrap.py` |
| **Line** | 70–115 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def bootstrap_sources() -> None:
```

Sabit kaynaklari search_sources tablosuna kaydet (idempotent).

ON CONFLICT (source_name) DO NOTHING ile tekrar calistirilabilir.
Mevcut kayitlari degistirmez; eksik olanlari ekler.

**Calls:** `execute()`, `close()`, `cursor()`, `error()`, `get_config()`, `connect()`, `info()`, `commit()`, `rollback()`

**Imports:** `logging`, `psycopg2`, `config.get_config`, `json`


### `register_source()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/registry_bootstrap.py` |
| **Line** | 118–180 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `register_search_source()` |

**Signature:**
```python
def register_source(
```

Runtime'da yeni kaynak ekle.

Args:
    source_name: Kaynak adi ("İBB Meclis Kararları").
    table_name: PostgreSQL tablo adi.
    search_columns: Aranacak kolonlar ["konu", "metin"].
    doc_type: Dokuman tipi ("ibb_karar").
    tenant_id: Qdrant tenant ("ibb").
    source_type: "external_db" veya "file_system".
    priority: Arama sirasi (dusuk = once).

Returns:
    bool: Basarili mi?

**Calls:** `execute()`, `close()`, `cursor()`, `error()`, `get_config()`, `connect()`, `dumps()`, `info()`, `commit()`, `rollback()`

**Imports:** `logging`, `psycopg2`, `config.get_config`, `json`


### `list_active_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/registry_bootstrap.py` |
| **Line** | 183–208 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `_load_connectors()` |

**Signature:**
```python
def list_active_sources() -> list[dict]:
```

Aktif kaynaklari listele.

**Calls:** `execute()`, `close()`, `cursor()`, `zip()`, `error()`, `get_config()`, `fetchall()`, `connect()`, `dict()`

**Imports:** `logging`, `psycopg2`, `config.get_config`, `json`

