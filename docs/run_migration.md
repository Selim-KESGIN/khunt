# run_migration.py
**Path:** `/home/gm/_rag_system_pro/run_migration.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `config.get_config`
- `psycopg2`
- `psycopg2.sql`
- `time`

## Functions

### `run_migration()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/run_migration.py` |
| **Line** | 8–113 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def run_migration() -> None:
```

Veritabani tablolari ve tsvector alanlarini gunceller.

Amaç:
    Mevzuat veritabani tablolarini RAG uyumlu hale getirmek icin kolon ekleme,
    tablo isimlendirme ve FTS tsvector guncellemelerini yapar.

Args:
    Yok.

Returns:
    None.

Raises:
    Exception: Veritabani baglantisi veya sorgu sirasinda olusan hatalar.

Kritik Notlar:
    tsvector guncellemeleri buyuk tablolarda uzun surebilir.

Side Effects:
    Veritabanindaki yargitay/danistay tablolarini yeniden isimlendirir,
    yeni kolo

**Calls:** `execute()`, `close()`, `cursor()`, `Identifier()`, `SQL()`, `get_config()`, `time()`, `connect()`, `print()`, `format()`

**Imports:** `time`, `psycopg2`, `psycopg2.sql`, `config.get_config`

