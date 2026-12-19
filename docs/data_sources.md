# data_sources.py
**Path:** `/home/gm/_rag_system_pro/data_sources.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 18

---

## Imports

- `collections.abc.Iterator`
- `config.get_config`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.pool`
- `psycopg2.sql`
- `typing.Any`

## Class: `DocumentSource`

PostgreSQL'den dokumanlari stream et.

Opsiyonel baglanti havuzu (PooledConnectionManager) destegi ile
yuksek throughput senaryolarinda performans optimizasyonu saglar.
Pool verilmezse her stream cagrisinda yeni baglanti acilir/kapanir
(mevcut davranis, dusuk hacimli islemler icin yeterli).

Args:
    dsn: PostgreSQL DSN; None ise config'den alinir.
    pool_manager: Opsiyonel PooledConnectionManager; verilirse havuz
                  kullanilir, yoksa her seferinde yeni baglanti.

Security:

**Methods:** 12

### `DocumentSource.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 104–110 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `get_config()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 112–130 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self):
```

Baglanti al: pool'dan veya yeni olustur.

Returns:
    psycopg2 connection. Pool varsa havuzdan, yoksa yeni.
    
Caller's responsibility: Baglantiyi _close() ile kapatmak veya havuza iade etmek.

**Calls:** `connect()`, `Error()`, `type()`, `getconn()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource._close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 132–137 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_safe_stream()`, `_safe_stream_karar()`, `count_all()`, `fetch_document()`, `fetch_documents_batch()` |

**Signature:**
```python
def _close(self, conn):
```

Baglantiyi kapat veya havuza geri birak.

**Calls:** `putconn()`, `close()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource._safe_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 139–194 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `stream_kanunlar()`, `stream_yonetmelikler()` |

**Signature:**
```python
def _safe_stream(
```

Generator-based stream with guaranteed connection cleanup.

Bu private metod generator finalization leak'ini onler.
Python generator'lari try/finally ile saglamdir; caller
generator'i tam tuketmezse finally bloğu calisir.

Args:
    conn: Acik PostgreSQL baglantisi.
    cursor_factory: Cursor factory (ornegin RealDictCursor).
    query: SQL sorgusu.
    params: Sorgu parametreleri.
    batch_size: Fetchmany batch boyutu.
    doc_type: "kanun" veya "yonetmelik".
    source_table: Kaynak tablo adi

**Calls:** `execute()`, `_close()`, `fetchmany()`, `cursor()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.stream_kanunlar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 196–217 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_stream_docs()`, `register_all_documents()` |

**Signature:**
```python
def stream_kanunlar(
```

Kanunlari stream et (leak-guaranteed).

P0-3: _safe_stream kullanarak baglanti her durumda kapatilir.
Generator tam tuketilmezse (break, exception) bile finally calisir.

**Calls:** `_connect()`, `_safe_stream()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.stream_yonetmelikler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 219–239 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_stream_docs()`, `register_all_documents()` |

**Signature:**
```python
def stream_yonetmelikler(
```

Yonetmelikleri stream et (leak-guaranteed).

P0-3: _safe_stream kullanarak baglanti her durumda kapatilir.

**Calls:** `_connect()`, `_safe_stream()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource._safe_stream_karar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 241–293 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `stream_yargitay_kararlari()`, `stream_danistay_kararlari()` |

**Signature:**
```python
def _safe_stream_karar(
```

Karar tablolari icin generator-based stream.

_safe_stream ile ayni leak-guarantee saglar ama karar
tablolari icin metin birlestirme (esas_no + karar_no + metin)
yapar.

Yields:
    Dokuman sozlugu; text = esas_no + karar_no + dava_turu + hukum + metin.

**Calls:** `execute()`, `join()`, `get()`, `cursor()`, `_close()`, `fetchmany()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.stream_yargitay_kararlari()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 295–316 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_stream_docs()`, `register_all_documents()` |

**Signature:**
```python
def stream_yargitay_kararlari(
```

Yargitay kararlarini stream et (leak-guaranteed).

P3-2: Yeni veri kaynagi; karar metni konu+ozet+karar_metni
birlesiminden olusur.

**Calls:** `_connect()`, `_safe_stream_karar()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.stream_danistay_kararlari()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 318–335 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_stream_docs()`, `register_all_documents()` |

**Signature:**
```python
def stream_danistay_kararlari(
```

Danistay kararlarini stream et (leak-guaranteed).

**Calls:** `_connect()`, `_safe_stream_karar()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.count_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 337–366 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_stats()` |

**Signature:**
```python
def count_all(self) -> dict[str, int]:
```

Toplam dokuman sayilari (kanun + yonetmelik + kararlar).

**Calls:** `execute()`, `fetchone()`, `cursor()`, `values()`, `sum()`, `Identifier()`, `SQL()`, `_connect()`, `_close()`, `format()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.fetch_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 368–442 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `_chunk_single_doc()`, `_process_doc_with_fetch()`, `_process_batch()` |

**Signature:**
```python
def fetch_document(
```

Veritabanindan tek dokuman al, havuz (pool) mantigini kullanarak.

**Calls:** `fetchone()`, `execute()`, `get()`, `join()`, `cursor()`, `Identifier()`, `error()`, `SQL()`, `replace()`, `_connect()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `DocumentSource.fetch_documents_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 444–535 |
| **Type** | method |
| **Complexity** | 19 ⚠️ |
| **Called by** | `_process_batch_parallel()` |

**Signature:**
```python
def fetch_documents_batch(
```

Birden fazla dokumanı tek seferde (batch) çeker. (N+1 Sorgu çözümü)
items: [{'doc_id': 'kanun_1', 'doc_type': 'kanun', 'source_table': 'kanunlar'}, ...]
Returns: { doc_id: { ... } }

**Calls:** `execute()`, `str()`, `get()`, `join()`, `cursor()`, `fetchall()`, `error()`, `next()`, `items()`, `replace()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


## Class: `PooledConnectionManager`

PostgreSQL baglanti havuzu yoneticisi.

Yuksek throughput senaryolarinda (~100+ dokuman/dakika) her dokuman
icin yeni baglanti acmak/kapatmak yerine baglanti havuzu kullanilir.
Bu, baglanti kurulum maliyetini ~%80-90 azaltir.

NOT: Pool kullanimi opsiyoneldir. Varsayilan kapalidir; PG_USE_POOL=true
cevre degiskeni ile aktif edilir. Mevcut davranis (her seferinde yeni
baglanti) korunur.

Args:
    dsn: PostgreSQL DSN (sifreli; ic kullanim icin)
    min_conn: Havuzdaki minimum baglanti sayisi (var

**Methods:** 4

### `PooledConnectionManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 45–62 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `ThreadedConnectionPool()`, `info()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `PooledConnectionManager.getconn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 64–66 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `getconn()`, `_connect()` |

**Signature:**
```python
def getconn(self):
```

Havuzdan baglanti al.

**Calls:** `getconn()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `PooledConnectionManager.putconn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 68–70 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `putconn()`, `_close()` |

**Signature:**
```python
def putconn(self, conn) -> None:
```

Baglantiyi havuza geri birak.

**Calls:** `putconn()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`


### `PooledConnectionManager.closeall()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/data_sources.py` |
| **Line** | 72–75 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `closeall()` |

**Signature:**
```python
def closeall(self):
```

Tum havuzu kapat.

**Calls:** `closeall()`, `info()`

**Imports:** `logging`, `collections.abc.Iterator`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `config.get_config`, `psycopg2.extras.RealDictCursor`, `psycopg2.pool`

