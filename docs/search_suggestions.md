# search_suggestions.py
**Path:** `/home/gm/_rag_system_pro/search_suggestions.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 17

---

## Imports

- `collections.OrderedDict`
- `config.get_config`
- `dataclasses.dataclass`
- `hashlib`
- `logging`
- `os`
- `psycopg2`
- `sys`
- `threading.Lock`
- `time`
- `typing.Any`

## Class: `SearchSuggestionEngine`

Gelismis arama oneri motoru.

uc kaynaktan onerileri birlestirir:
    1. Populer sorgular (search_history tablosu)
    2. Hukuki terimler (onceden tanimli)
    3. Dokuman basliklari (PostgreSQL)

LRU cache ile tekrarlanan sorgulari hizli yanit verir.

Kullanim:
    engine = SearchSuggestionEngine()
    suggestions = engine.get_suggestions("egitim", max=5)

    # Arama kaydet (populerlik icin)
    engine.record_search("egitim kanunu")

Args:
    cache_size: LRU cache boyutu.
    cache_ttl: Cache

**Methods:** 14

### `SearchSuggestionEngine.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 175–184 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `get_config()`, `OrderedDict()`, `Lock()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._init_search_history_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 193–194 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def _init_search_history_db(self) -> None:
```

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.record_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 196–247 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `search_endpoint()`, `record_search()` |

**Signature:**
```python
def record_search(self, query: str) -> None:
```

Arama sorgusunu populerlik icin kaydet.

Args:
    query: Kullanicinin arama sorgusu.

Side Effects:
    - search_history tablosuna INSERT/UPDATE yapar.

Security:
    - query PII icerebilir; loglarda maskeleme uygulanir.

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `encode()`, `hexdigest()`, `md5()`, `connect()`, `len()`, `lower()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._get_popular_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 249–294 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_suggestions()` |

**Signature:**
```python
def _get_popular_suggestions(
```

Populer sorgulardan oneriler al.

Args:
    partial: Kismi sorgu metni.
    max_suggestions: Maksimum oneri sayisi.

Returns:
    List[SuggestionItem]: Populer oneriler.

**Calls:** `execute()`, `close()`, `cursor()`, `fetchall()`, `SuggestionItem()`, `connect()`, `debug()`, `max()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._get_term_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 300–342 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `get_suggestions()` |

**Signature:**
```python
def _get_term_suggestions(
```

Hukuki terimler sozlugunden oneriler al.

Args:
    partial: Kismi sorgu metni.
    max_suggestions: Maksimum oneri sayisi.

Returns:
    List[SuggestionItem]: Terim onerileri.

**Calls:** `any()`, `SuggestionItem()`, `lower()`, `split()`, `startswith()`, `append()`, `sort()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._get_document_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 348–411 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `get_suggestions()` |

**Signature:**
```python
def _get_document_suggestions(
```

Dokuman basliklarindan oneriler al.

Args:
    partial: Kismi sorgu metni.
    max_suggestions: Maksimum oneri sayisi.

Returns:
    List[SuggestionItem]: Dokuman onerileri.

Security:
    partial parameterized query ile islenir.

**Calls:** `execute()`, `fetchall()`, `cursor()`, `SuggestionItem()`, `connect()`, `len()`, `debug()`, `append()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._cache_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 417–427 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_suggestions()`, `create()` |

**Signature:**
```python
def _cache_key(self, partial: str, max_suggestions: int) -> str:
```

Cache anahtari uret.

Args:
    partial: Kismi sorgu.
    max_suggestions: Maksimum oneri.

Returns:
    str: Cache anahtari.

**Calls:** `lower()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._get_from_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 429–448 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_suggestions()` |

**Signature:**
```python
def _get_from_cache(self, key: str) -> list[SuggestionItem] | None:
```

Cache'ten onerileri al.

Args:
    key: Cache anahtari.

Returns:
    Optional[List[SuggestionItem]]: Cache'teki oneriler veya None.

**Calls:** `time()`, `move_to_end()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine._set_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 450–467 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_suggestions()` |

**Signature:**
```python
def _set_cache(
```

Cache'e onerileri kaydet.

Args:
    key: Cache anahtari.
    value: Oneriler listesi.

**Calls:** `time()`, `len()`, `move_to_end()`, `popitem()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.get_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 473–549 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `get_suggestions_with_meta()`, `_search_internal()`, `test_get_suggestions_short_query()`, `test_get_suggestions_empty()`, `document_suggestions()`, `search_suggestions_endpoint()`, `search_suggestions()` |

**Signature:**
```python
def get_suggestions(
```

Tum kaynaklardan birlestirilmis oneriler al.

Populer sorgular > hukuki terimler > dokuman basliklari
sirasinda birlestirir. Skorlama ile en iyi onerileri
secip metin listesi olarak dondurur.

Args:
    partial: Kullanicinin girdigi kismi metin (min 2 karakter).
    max_suggestions: Maksimum oneri sayisi (1-20).

Returns:
    List[str]: Sirali oneri metinleri listesi.

Raises:
    ValueError: partial 2 karakterden kisa veya bos ise.

Performance:
    - Cache hit: ~1-2 ms
    - Cache miss: ~20-50

**Calls:** `_get_document_suggestions()`, `_get_term_suggestions()`, `_set_cache()`, `values()`, `_get_from_cache()`, `_get_popular_suggestions()`, `len()`, `lower()`, `sorted()`, `debug()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.get_suggestions_with_meta()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 551–597 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `search_suggestions()` |

**Signature:**
```python
def get_suggestions_with_meta(
```

Onerileri meta veri ile dondur.

Args:
    partial: Kismi sorgu metni.
    max_suggestions: Maksimum oneri.

Returns:
    List[Dict]: [{text, source, score, frequency}, ...]

**Calls:** `get_suggestions()`, `any()`, `strip()`, `startswith()`, `len()`, `lower()`, `set()`, `append()`, `add()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 603–626 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Oneri motoru istatistiklerini dondur.

Returns:
    Dict: {cache_size, cache_hit_count, popular_queries_count,
           legal_terms_count}

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `connect()`, `len()`, `debug()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.clear_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 628–636 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `close()` |

**Signature:**
```python
def clear_cache(self) -> None:
```

Cache'i temizle.

Side Effects:
    - LRU cache bosaltilir.

**Calls:** `clear()`, `info()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


### `SearchSuggestionEngine.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 638–640 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

Kaynaklari temizle.

**Calls:** `clear_cache()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`


## Class: `SuggestionItem`

Tek oneri kaydi.

Attributes:
    text: Oneri metni.
    source: Kaynak (popular/terms/documents).
    score: Birlestirilmis skor (0-1).
    frequency: Kac kez aranmis (populer icin).

**Methods:** 1

### `SuggestionItem.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/search_suggestions.py` |
| **Line** | 128–135 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Calls:** `round()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `collections.OrderedDict`, `dataclasses.dataclass`, `threading.Lock`

