# backend.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/backend.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 17

---

## Imports

- `config.get_config`
- `connectors.registry_bootstrap.register_source`
- `dataclasses.dataclass`
- `dataclasses.field`
- `embedder_factory.EmbedderFactory`
- `health.SystemHealth`
- `hybrid_search.ClarificationNeeded`
- `hybrid_search.HybridSearchEngine`
- `hybrid_search.PostgreSearch`
- `logging`
- `metrics.MetricsCollector`
- `os`
- `pipeline_orchestrator.DLQManager`
- `pipeline_orchestrator.OutboxManager`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `qdrant_manager.QdrantManager`
- `sys`
- `threading`
- `time`
- `traceback`
- `typing.Any`

## Class: `IngestStats`

Ingestion istatistikleri.

Pipeline'in mevcut durumunu ozetler.

Args:
    status: Pipeline durumu (idle | running | paused | completed).
    total_docs: Toplam dokuman sayisi.
    processed: Islenen dokuman sayisi.
    failed: Basarisiz dokuman sayisi.
    pending: Bekleyen dokuman sayisi.
    current_doc: Su an islenen dokuman ID'si.
    elapsed_seconds: Gecen sure.
    docs_per_second: Islem hizi.
    stage: Su anki asama (chunking | embedding | upserting | idle).
    dlq_count: DLQ'daki doku

**Methods:** 1

### `IngestStats.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 151–164 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


## Class: `RAGBackend`

RAG Pipeline arka uc koprusu.

    Mevcut pipeline modullerini (hybrid_search, health, metrics, vb.)
Reflex UI icin sarar. Her metod bagimsiz calisir;
embedder ve Qdrant baglantilari metod icinde olusturulur/kapatilir.

    Kullanim:
        backend = RAGBackend()

        # Arama
        results, llm_context = backend.search("sorgu metni", doc_types=["kanun"])

        # Saglik kontrolu
        report = backend.check_health()

        # Metrikler
        metrics = backend.get_metrics()

    Arg

**Methods:** 12

### `RAGBackend.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 214–220 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend._get_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 222–254 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `search()` |

**Signature:**
```python
def _get_embedder(self) -> Any:
```

Singleton embedder dondur; ilk cagrida olusturur.

BGE-M3 model yuklemesi ~10-30 sn surer; singleton ile
bu maliyet sadece bir kez odenir.

Returns:
    Any: Embedder instance (EmbedderInterface uyumlu).

Thread-Safety:
    threading.Lock ile korunur; coklu thread ayni anda
    model yuklemez.

**Calls:** `time()`, `info()`, `create()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend._get_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 256–284 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `search()` |

**Signature:**
```python
def _get_qdrant(self) -> Any:
```

Singleton QdrantManager dondur; ilk cagrida baglanir.

Returns:
    Any: Bagli QdrantManager instance.

Raises:
    ConnectionError: Qdrant'a baglanamazsa.

Thread-Safety:
    threading.Lock ile korunur.

**Calls:** `info()`, `connect()`, `ConnectionError()`, `QdrantManager()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 286–402 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(
```

Hibrit arama yap.

Pipeline: BM25 FTS -> Vector Search -> RRF -> Cross-Encoder Rerank.

Args:
    query: Arama sorgusu (bos degilse).
    doc_types: Dokuman tipi filtresi; None ise hepsi.
               Ornek: ["kanun", "yonetmelik"].
    top_k: Nihai sonuc sayisi (score_threshold verilirse goz ardi edilir).
    tenant_id: Tenant filtresi (kanun, yonetmelik, vb.)
    score_threshold: Cosine esik degeri. Verilirse top_k goz ardi edilir,
        esik ustu tum sonuclar donulur.

Returns:
    Tuple[

**Calls:** `type()`, `close()`, `info()`, `format_exc()`, `error()`, `_get_qdrant()`, `MetricsCollector()`, `append()`, `time()`, `isinstance()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.check_health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 404–444 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `check_health()`, `health_endpoint()` |

**Signature:**
```python
def check_health(self) -> dict[str, Any]:
```

Sistem saglik durumunu kontrol et.

        Tum bilesenlerin (PostgreSQL, Qdrant, GPU, ONNX, Config)
saglik durumunu dondurur.

        Returns:
            Dict[str, Any]:
                - status: "ok" | "warning" | "critical" (genel durum).
                - timestamp: ISO 8601 formatinda kontrol zamani.
                - components: Her bilesenin saglik durumu.
                - summary: Ok/warning/critical sayisi.

        Performance:
            ~1-3 sn; Qdrant ve PostgreSQL baglanti test

**Calls:** `error()`, `str()`, `SystemHealth()`, `check_all()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.get_metrics()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 446–487 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `metrics_endpoint()` |

**Signature:**
```python
def get_metrics(self) -> dict[str, Any]:
```

Pipeline metriklerini al.

Prometheus-format metriklerin ozetini dondurur.

Returns:
    Dict[str, Any]:
        - docs_processed: Islenen dokuman sayisi.
        - chunks_created: Olusturulan chunk sayisi.
        - searches_total: Toplam arama sayisi.
        - cache_hits: Cache hit sayisi.
        - cache_misses: Cache miss sayisi.
        - embedding_duration: Embedding sure istatistikleri.
        - search_duration: Arama sure istatistikleri.
        - uptime_seconds: Uptime.

Performance:

**Calls:** `str()`, `error()`, `get_summary()`, `MetricsCollector()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.get_ingestion_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 489–538 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `load_stats()`, `ingest_status()` |

**Signature:**
```python
def get_ingestion_stats(self) -> dict[str, Any]:
```

Ingestion istatistiklerini al.

Outbox ve DLQ durumunu sorgular.

Returns:
    Dict[str, Any]:
        - status: Pipeline durumu.
        - pending: Bekleyen dokuman sayisi.
        - processing: Islenen dokuman sayisi.
        - completed: Tamamlanan dokuman sayisi.
        - failed: Basarisiz dokuman sayisi.
        - dlq_count: DLQ'daki dokuman sayisi.

Performance:
    ~100-200 ms; PostgreSQL sorgusu icerir.

Security:
    DSN sifreleri loglanmaz.

**Calls:** `str()`, `close()`, `get()`, `error()`, `OutboxManager()`, `len()`, `get_unresolved()`, `DLQManager()`, `get_stats()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.get_document_count()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 540–573 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `stats_endpoint()` |

**Signature:**
```python
def get_document_count(self) -> dict[str, int]:
```

PostgreSQL'deki dokuman sayilarini al.

Returns:
    Dict[str, int]:
        - kanunlar: Kanun sayisi.
        - yonetmelikler: Yonetmelik sayisi.
        - toplam: Toplam dokuman sayisi.

Performance:
    ~50-100 ms; COUNT(*) sorgusu.

Security:
    DSN sifreleri loglanmaz.

**Calls:** `fetchone()`, `execute()`, `str()`, `cursor()`, `error()`, `get_config()`, `connect()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.get_search_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 575–636 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def get_search_suggestions(self, partial: str, max_suggestions: int = 5) -> list[str]:
```

Arama onerileri uret.

        Kismi sorguya gore popular sorgu ve dokuman basliklarindan
oneriler uretir.

        Args:
            partial: Kullanicinin girdigi kismi metin.
            max_suggestions: Maksimum oneri sayisi.

        Returns:
            List[str]: Oneri metinleri listesi.

        Performance:
            ~50-100 ms; PostgreSQL ILIKE sorgusu.

        Security:
            partial parametresi parameterized query ile islenir;
            SQL injection riski yoktur.

**Calls:** `execute()`, `cursor()`, `fetchall()`, `error()`, `get_config()`, `len()`, `connect()`, `strip()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.list_search_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 638–682 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `list_search_sources_endpoint()` |

**Signature:**
```python
def list_search_sources(self) -> list[dict[str, Any]]:
```

Tanimli arama kaynaklarini listele.

DINAMIK KAYNAK YONETIMI:
search_sources tablosundaki tum kaynaklari dondurur.
Yeni kaynak eklendiginde otomatik gorunur.

Returns:
    List[Dict[str, Any]]: Her kaynak icin:
        - source_name: Kaynak adi
        - source_type: Kaynak tipi
        - connector_type: Connector tipi
        - table_name: PostgreSQL tablo adi
        - doc_type: Dokuman tipi
        - is_active: Aktif mi
        - priority: Arama onceligi

Performance:
    ~20-50 ms; basit SEL

**Calls:** `execute()`, `fetchall()`, `cursor()`, `error()`, `get_config()`, `connect()`, `dict()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.reload_search_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 684–700 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `reload_sources_endpoint()` |

**Signature:**
```python
def reload_search_sources(self) -> dict[str, str]:
```

Arama kaynaklarini yeniden yukle.

Yeni kaynak eklendiginde cache'i temizler.

Returns:
    Dict[str, str]: {"status": "ok", "message": "..."}

**Calls:** `str()`, `close()`, `error()`, `reload_sources()`, `PostgreSearch()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `RAGBackend.register_search_source()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 702–756 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `register_source_endpoint()` |

**Signature:**
```python
def register_search_source(self, source_config: dict[str, Any]) -> dict[str, Any]:
```

Yeni arama kaynagi ekle.

DINAMIK KAYNAK YONETIMI:
Runtime'da yeni kaynak eklemek icin.

Args:
    source_config: Kaynak konfigurasyonu:
        - source_name (str): Kaynak adi
        - source_type (str): postgres | file | api
        - connector_type (str): Connector tipi
        - connection_url (str): PostgreSQL URL (opsiyonel)
        - table_name (str): Tablo adi
        - search_columns (List[str]): Arama kolonlari
        - doc_type (str): Dokuman tipi
        - tenant_id (str): Tenant I

**Calls:** `str()`, `close()`, `register_source()`, `get()`, `error()`, `reload_sources()`, `PostgreSearch()`

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


## Class: `SearchResultUI`

UI uyumlu arama sonucu.

hybrid_search.SearchResult'tan UI icin sadelestirilmis versiyon.
JSON-serializable olmasi gerekir (Reflex state'e atanir).

Args:
    doc_type: Dokuman tipi (kanun, yonetmelik, vb.)
    title: Dokuman basligi.
    section_path: Hiyerarsik yol (ornegin "KISIM I > Madde 5 > f.2").
    text: Chunk metni (kisaltilmis).
    final_score: Nihai skor (0-1 arasi).
    rrf_score: RRF birlestirme skoru.
    rerank_score: Cross-encoder rerank skoru.
    bm25_score: BM25 FTS skoru.

**Methods:** 1

### `SearchResultUI.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/backend.py` |
| **Line** | 90–111 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

        Reflex state'e atama icin gerekli; dataclass'lar
dogrudan JSON'a cevrilemez.

        Returns:
            Dict[str, Any]: Tum alanlari iceren sozluk.

**Imports:** `logging`, `os`, `sys`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`

