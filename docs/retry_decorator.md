# retry_decorator.py
**Path:** `/home/gm/_rag_system_pro/retry_decorator.py`
**Functions:** 2 | **Classes:** 2
**Chunks:** 7

---

## Imports

- `asyncio`
- `collections.abc.Callable`
- `functools`
- `inspect`
- `logging`
- `time`
- `typing.Any`

## Functions

### `retry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/retry_decorator.py` |
| **Line** | 151–290 |
| **Type** | function |
| **Complexity** | 20 ⚠️ |
| **Called by** | `_generate_with_retry()`, `ingest_document_task()` |

**Signature:**
```python
def retry(
```

Universal retry decorator.

Fonksiyon cagrilarini otomatik olarak tekrar dener.
Exponential backoff, secici exception handling ve callback
destegi saglar.

Args:
    max_retries: Maksimum deneme sayisi; 0 ise varsayilan 3.
    base_delay: Temel bekleme suresi (saniye); 0 ise varsayilan 1.0.
    exponential: True ise exponential backoff (varsayilan).
    max_delay: Maksimum bekleme suresi (saniye); 0 ise varsayilan 60.0.
    exceptions: Yakalanacak exception tuple'i.
    skip_exceptions: Retry ya

**Calls:** `RetryConfig()`, `wraps()`, `sleep()`, `type()`, `str()`, `RetryError()`, `error()`, `iscoroutinefunction()`, `compute_delay()`, `on_failure()`

**Imports:** `functools`, `logging`, `time`, `collections.abc.Callable`, `typing.Any`, `asyncio`, `inspect`


### `get_retry_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/retry_decorator.py` |
| **Line** | 293–307 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def get_retry_config(func: Callable) -> RetryConfig | None:
```

Bir fonksiyonun retry yapilandirmasini al.

Args:
    func: @retry ile dekore edilmis fonksiyon.

Returns:
    RetryConfig veya None (retry decorator yoksa).

Kullanim:
    config = get_retry_config(my_function)
    if config:
        print(f"Max retries: {config.max_retries}")

**Calls:** `getattr()`

**Imports:** `functools`, `logging`, `time`, `collections.abc.Callable`, `typing.Any`, `asyncio`, `inspect`


## Class: `RetryConfig`

Retry davranisini yapilandirmak icin veri sinifi.

Bu sinif @retry decorator'unun parametrelerini gruplar;
merkezi yapilandirma icin kullanilabilir.

Args:
    max_retries: Maksimum deneme sayisi; varsayilan 3.
                 0 ise retry yapilmaz.
    base_delay: Deneme arasi temel bekleme suresi (saniye); varsayilan 1.0.
    exponential: True ise exponential backoff uygulanir (1, 2, 4, 8...).
                 False ise sabit bekleme (base_delay).
    max_delay: Maksimum bekleme suresi (saniye

**Methods:** 2

### `RetryConfig.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/retry_decorator.py` |
| **Line** | 86–106 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Imports:** `functools`, `logging`, `time`, `collections.abc.Callable`, `typing.Any`, `asyncio`, `inspect`


### `RetryConfig.compute_delay()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/retry_decorator.py` |
| **Line** | 108–127 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `retry()` |

**Signature:**
```python
def compute_delay(self, attempt: int) -> float:
```

Attempt numarasina gore bekleme suresi hesapla.

Args:
    attempt: Su anki deneme numarasi (1-based).

Returns:
    float: Bekleme suresi (saniye).

Critical Notes:
    - exponential=True: delay = min(base_delay * 2^(attempt-1), max_delay)
    - exponential=False: delay = base_delay
    - attempt=1 (ilk retry): exponential modda base_delay kadar bekle

**Calls:** `min()`

**Imports:** `functools`, `logging`, `time`, `collections.abc.Callable`, `typing.Any`, `asyncio`, `inspect`


## Class: `RetryError`

Tum retry'ler basarisiz oldugunda firlatilan hata.

Attributes:
    last_exception: Son yakalanan exception.
    total_attempts: Toplam deneme sayisi (1 + max_retries).

**Methods:** 1

### `RetryError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/retry_decorator.py` |
| **Line** | 138–144 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, last_exception: BaseException, total_attempts: int) -> None:
```

**Calls:** `super()`, `type()`, `__init__()`

**Imports:** `functools`, `logging`, `time`, `collections.abc.Callable`, `typing.Any`, `asyncio`, `inspect`

