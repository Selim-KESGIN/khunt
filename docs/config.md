# config.py
**Path:** `/home/gm/_rag_system_pro/config.py`
**Functions:** 3 | **Classes:** 14
**Chunks:** 24

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`
- `dotenv.load_dotenv`
- `feature_flags.is_feature_enabled`
- `logging`
- `os`
- `pathlib.Path`
- `platform`
- `secrets_manager.resolve_secret_value`
- `signal`
- `threading`
- `torch`

## Functions

### `get_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 555–572 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `check_all()`, `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `_check_onnx()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def get_config() -> AppConfig:
```

Global konfigurasyon instance'ini dondurur (thread-safe).

Ilk cagrida AppConfig olusturulur. Sonraki cagrilar ayni
instance'i dondurur. Lock ile korunur; multi-thread cagrilar
guvenlidir.

Returns:
    AppConfig: Yapilandirma kok objesi.

Thread-Safety:
    threading.Lock ile korunur; thread-safe'dir.

**Calls:** `AppConfig()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


### `reload_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 575–586 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `enable_hot_reload()` |

**Signature:**
```python
def reload_config() -> AppConfig:
```

Konfigurasyonu yeniden yukler (thread-safe).

Lock altinda calisir; race condition olusmaz.

Returns:
    AppConfig: Yeni yapilandirma objesi.

**Calls:** `AppConfig()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


### `enable_hot_reload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 589–657 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def enable_hot_reload() -> None:
```

SIGHUP sinyali ile hot config reload aktiflestir (P1-5).

Bu fonksiyon cagrildiginda, surece SIGHUP sinyali gonderildiginde
.env dosyasi yeniden yuklenir ve config guncellenir.

Kullanim:
    # Uygulama baslangicinda
    from config import enable_hot_reload
    enable_hot_reload()

    # .env guncellendikten sonra
    kill -SIGHUP <pid>

Side Effects:
    signal.SIGHUP handler'i degistirilir.

Platform:
    SIGHUP sinyali Unix/Linux/macOS'ta mevcuttur.
    Windows'ta bu sinyal yoktur; bu nedenle

**Calls:** `system()`, `type()`, `reload_config()`, `error()`, `load_dotenv()`, `signal()`, `info()`, `warning()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


## Class: `AppConfig`

Tum konfigurasyonlarin birlesimi.

__post_init__ olusturma sirasinda gerekli dizinleri otomatik yaratir.
Bu sayede pipeline calistiginda "dizin bulunamadi" hatasi olusmaz.

Args:
    (tum alt yapilandirma siniflari varsayilan degerlerle olusturulur)

Side Effects:
    log_file dizini ve checkpoint_dir otomatik olarak olusturulur.

**Methods:** 1

### `AppConfig.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 516–545 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def __post_init__(self):
```

Gerekli dizinleri otomatik olustur.

log_file ve checkpoint_dir yollarinda yer alan dizinler yoksa
pathlib.Path.mkdir ile recursively olusturulur (exist_ok=True).
Bu cagri fail-safe'tir; dizin zaten varsa sessizce gecer.

Side Effects:
    - log_file parent dizinleri olusturulur (ornegin ./logs/)
    - checkpoint_dir dizini olusturulur (ornegin ./checkpoints/)

Raises:
    OSError: Dizin olusturma yetkisi yoksa (permission denied,
             read-only filesystem, vb.). Bu durumda pipeline'in

**Calls:** `mkdir()`, `exists()`, `Path()`, `debug()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


## Class: `BGEM3Config`

BGE-M3 Embedding Model Ayarlari

**Methods:** 0

## Class: `BackpressureConfig`

Backpressure ve Rate Limiting ayarlari.

**Methods:** 0

## Class: `ChunkingConfig`

Semantic Chunking Ayarlari - Hukuki metinler icin optimize

**Methods:** 0

## Class: `DLQConfigV2`

Dead Letter Queue v2 ayarlari.

**Methods:** 0

## Class: `DatabaseConfig`

PostgreSQL baglanti ayarlari.

Security Notu:
    dsn property tam DSN (sifreli) dondurur; bu baglanti kurulumunda
    kullanilir. Loglama veya disa aktarim icin masked_dsn kullanilmalidir.
    password alani HICBIR ZAMAN loglanmamali veya API response'una
    konulmamalidir.

**Methods:** 3

### `DatabaseConfig.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 68–70 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __post_init__(self):
```

**Calls:** `resolve_secret_value()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


### `DatabaseConfig.dsn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 73–86 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def dsn(self) -> str:
```

Tam PostgreSQL DSN (sifre acik).

Returns:
    str: postgresql://user:password@host:port/database

Security:
    Bu deger loglanmamalidir. Loglama icin masked_dsn kullanin.

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


### `DatabaseConfig.masked_dsn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 89–102 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def masked_dsn(self) -> str:
```

Sifre gizlenmis DSN; loglama ve monitoring icin kullanilir.

Returns:
    str: postgresql://user:***@host:port/database

Security:
    Sifre yerine *** konur. Hicbir sekilde gercek sifre icermez.

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


## Class: `DriftConfig`

Embedding Drift Management Ayarlari (FAZ 2.7)

Vektor uzayinda model drift'ini tespit etmek, shadow indexing
ile yeni model versiyonlarini test etmek ve gerektiginde
rolling reindex tetiklemek icin kullanilir.

**Methods:** 0

## Class: `EventConfig`

Event-Driven mimari ayarlari (Redis Stream / RabbitMQ / NOTIFY).

**Methods:** 0

## Class: `HybridSearchConfig`

Hibrit Arama Ayarlari

**Methods:** 0

## Class: `IngestionStateConfig`

Idempotent ingestion + WAL manifest ayarlari.

**Methods:** 0

## Class: `Neo4jConfig`

Neo4j Graph Database ayarlari

**Methods:** 1

### `Neo4jConfig.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 132–134 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __post_init__(self):
```

**Calls:** `resolve_secret_value()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


## Class: `ONNXConfig`

ONNX Runtime ayarlari.

ONNX Runtime, BGE-M3 modelini CPU'da 5-10x daha hizli calistirir.
GPU yoksa veya hizli inference gerekiyorsa bu ayarlari kullanin.

Gereksinimler:
    pip install onnx onnxruntime

Kullanim:
    cfg = get_config()
    if cfg.onnx.enabled:
        embedder = ONNXEmbedder(cfg.onnx.model_path)

Performans:
    - FP16 ile 2x daha hizli (destekleyen CPU'larda)
    - 0 intra_op_thread: otomatik thread sayisi (varsayilan)
    - CPU-bound senaryolarda thread sayisi artirilabilir

**Methods:** 0

## Class: `PipelineConfig`

Pipeline Orchestrator Ayarlari

**Methods:** 1

### `PipelineConfig.get_dynamic_batch_size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 275–326 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `__init__()` |

**Signature:**
```python
def get_dynamic_batch_size(self) -> int:
```

GPU VRAM'e gore dinamik embedding batch size hesapla.

BGE-M3 FP16 inference sirasinda her chunk icin ~100KB VRAM kullanir
(model aktivasyonlari + attention matrisleri + cikti vektoru).
Guvenli formul: (bos_VRAM_GB * 0.7) / 100KB = guvenli chunk sayisi

Returns:
    int: Guvenli batch size (8-256 arasi). RTX 5090 32GB ~200-250.

Critical Notes:
    - GPU yoksa veya torch yuklenemezse 8 (CPU guvenli degeri).
    - VRAM tespiti runtime'da yapilir; model yuklenmis olabilir.
    - %30 guvenlik marji

**Calls:** `min()`, `get()`, `memory_allocated()`, `is_available()`, `int()`, `get_device_properties()`, `memory_stats()`, `max()`

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`


## Class: `QdrantConfig`

Qdrant vektor veritabani ayarlari

**Methods:** 1

### `QdrantConfig.url()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/config.py` |
| **Line** | 120–121 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def url(self) -> str:
```

**Imports:** `logging`, `os`, `threading`, `dataclasses.dataclass`, `dataclasses.field`, `pathlib.Path`, `secrets_manager.resolve_secret_value`, `feature_flags.is_feature_enabled`

