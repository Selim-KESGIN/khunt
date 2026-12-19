# drift_manager.py
**Path:** `/home/gm/_rag_system_pro/drift_manager.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 15

---

## Imports

- `async_pipeline.AsyncEmbeddingPipeline`
- `asyncio`
- `config.DriftConfig`
- `config.get_config`
- `copy`
- `dataclasses.dataclass`
- `dataclasses.field`
- `datetime.UTC`
- `datetime.datetime`
- `logging`
- `numpy`
- `qdrant_manager.QdrantManager`
- `typing.Any`

## Class: `DriftManager`

Embedding drift yonetimi, shadow indexing ve rolling reindex.

FAZ 2.7: Vektor uzayi kalitesini monitor eder; model degisikligi,
veri degisikligi veya adversarial input nedeniyle embedding dagiliminda
bozulma olup olmadigini tespit eder.

Drift Tespit Stratejisi:
    1. Qdrant'tan rastgele N vektor orneklem cek.
    2. Pairwise cosine similarity matrisi hesapla.
    3. mean_sim - threshold * std_sim < 0.5 ise drift flag.
    4. Ayrica tenant bazli drift analizi yap (kanun vs yargitay).

Shadow I

**Methods:** 10

### `DriftManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 169–188 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `info()`, `get_config()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager._get_qm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 190–204 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `check_drift()`, `create_shadow_collection()`, `run()`, `_fetch_qdrant_docs()`, `process_event()` |

**Signature:**
```python
def _get_qm(self) -> Any:
```

Lazy QdrantManager baslatma.

Returns:
    QdrantManager: Bagli instance.

Raises:
    RuntimeError: Baglanti basarisizsa.

**Calls:** `RuntimeError()`, `connect()`, `QdrantManager()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.check_drift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 206–316 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def check_drift(
```

FAZ 2.7: Embedding drift tespiti.

Qdrant'tan rastgele vektor orneklem ceker; pairwise cosine
similarity dagilimini analiz eder. mean - threshold * std
kritik esiginin altina duserse drift flag'i kaldirilir.

Args:
    sample_size: Orneklem boyutu; None ise DRIFT_SAMPLE_SIZE.
    tenant_id: Sadece belirli tenant icin drift check; None ise tum.

Returns:
    DriftReport: Drift durumu ve onerisi.

Performance:
    - Qdrant scroll: O(N) where N = sample_size.
    - Pairwise similarity: O(S^2) where

**Calls:** `float()`, `append()`, `dot()`, `min()`, `DriftReport()`, `error()`, `pop()`, `len()`, `max()`, `_get_qm()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager._sample_vectors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 318–361 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `check_drift()` |

**Signature:**
```python
def _sample_vectors(
```

Qdrant'tan rastgele vektor orneklem cek.

Args:
    qm: QdrantManager instance.
    sample_size: Hedef orneklem boyutu.
    tenant_id: Tenant filtresi.

Returns:
    np.ndarray: (N, D) boyutlu vektor matrisi.

Performance:
    O(N) scroll; her batch 100-1000 nokta.

**Calls:** `get()`, `zeros()`, `scroll_all()`, `append()`, `array()`, `vstack()`, `warning()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.create_shadow_collection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 363–405 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def create_shadow_collection(self, new_version: str) -> ShadowIndexStatus:
```

FAZ 2.7: Shadow collection olustur.

Uretim collection'una dokunmadan yeni embedding versiyonu ile
paralel collection olusturur. A/B test icin hazirlik.

Args:
    new_version: Yeni embedding versiyon tag'i (ornegin "bge-m3-v2").

Returns:
    ShadowIndexStatus: Shadow indexing durumu.

Side Effects:
    Qdrant'ta yeni collection olusturur.

**Calls:** `ShadowIndexStatus()`, `create_collection()`, `QdrantManager()`, `delete_collection()`, `deepcopy()`, `collection_exists()`, `warning()`, `info()`, `_get_qm()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.run_shadow_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 407–457 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def run_shadow_index(
```

Shadow collection'a orneklem dokumanlari indexle.

Args:
    docs_sample: Indexlenecek orneklem dokuman sayisi.
    tenant_id: Sadece belirli tenant'dan orneklem al.

Returns:
    ShadowIndexStatus: Guncel durum.

Side Effects:
    Qdrant shadow collection'a yazma yapar.

**Calls:** `QdrantManager()`, `run()`, `error()`, `get_config()`, `deepcopy()`, `RuntimeError()`, `info()`, `AsyncEmbeddingPipeline()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.ab_test()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 459–500 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def ab_test(
```

FAZ 2.7: A/B test - eski vs yeni embedding versiyonu.

Ayni query seti ile eski collection ve shadow collection'da
arama yapar; sonuclari karsilastirir.

Args:
    query_set_path: Golden query set JSON dosyasi; None ise
                    built-in mini query set kullanir.
    ratio: Traffic yonlendirme orani (0.0 = kapali, 0.1 = %10).

Returns:
    Dict: A/B test sonuclari (precision, recall, latency).

Side Effects:
    Config'deki ab_test_ratio guncellenir.

**Calls:** `info()`, `warning()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.trigger_rolling_reindex()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 502–537 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def trigger_rolling_reindex(
```

FAZ 2.7: Rolling reindex tetikle.

Sadece drift tespit edilen dokumanlari yeniden embed eder.
Tum koleksiyonu silip bastan olusturmak yerine hedefli
reindex yapar (downtime olmadan).

Args:
    tenant_id: Sadece belirli tenant'i reindex et.
    doc_ids: Belirli dokuman ID'lerini reindex et; None ise
             drift tespit edilen tum dokumanlar.

Returns:
    Dict: Reindex durumu (queued_docs, status).

Side Effects:
    Outbox'a reindex kaydi ekler; async worker isler.

**Calls:** `info()`, `len()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.get_history()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 539–548 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def get_history(self, limit: int = 10) -> list[dict[str, Any]]:
```

Son drift raporlarini getir.

Args:
    limit: Maksimum rapor sayisi.

Returns:
    List[Dict]: DriftReport listesi (JSON formatinda).

**Calls:** `to_dict()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


### `DriftManager.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 550–564 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

DriftManager saglik kontrolu.

Returns:
    Dict: status, last_check, history_count, shadow_status.

**Calls:** `len()`, `to_dict()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


## Class: `DriftReport`

Drift tespit raporu.

Attributes:
    is_drifted: True ise vektor uzayinda anlamli bozulma tespit edildi.
    drift_score: 0.0-1.0 arasi drift siddeti (1.0 = ciddi drift).
    mean_similarity: Mevcut embedding'lerin ortalama pairwise similarity.
    std_similarity: Pairwise similarity standart sapmasi.
    threshold: Reindex tetikleme esigi (config.drift.reindex_threshold).
    sample_size: Drift analizinde kullanilan orneklem boyutu.
    version: Analiz edilen embedding versiyonu.
    timestamp

**Methods:** 1

### `DriftReport.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 76–88 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Calls:** `round()`

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`


## Class: `ShadowIndexStatus`

Shadow indexing durumu.

Attributes:
    shadow_collection: Qdrant shadow collection adi.
    base_collection: Kaynak uretim collection adi.
    new_version: Yeni embedding versiyonu.
    docs_indexed: Shadow'da indexlenen dokuman sayisi.
    docs_total: Hedef toplam dokuman sayisi.
    status: "creating", "indexing", "ready", "ab_testing", "promoted", "discarded".
    created_at: Shadow collection olusturulma zamani.

**Methods:** 1

### `ShadowIndexStatus.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/drift_manager.py` |
| **Line** | 112–121 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

**Imports:** `logging`, `dataclasses.dataclass`, `dataclasses.field`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.DriftConfig`

