# ram_monitor.py
**Path:** `/home/gm/_rag_system_pro/ram_monitor.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `gc`
- `logging`
- `os`
- `psutil`
- `torch`

## Class: `RAMMonitor`

Sistem RAM OOM koruması.

Args:
    high_threshold: Yüksek eşik (0-1). Aşılınca GC + CUDA temizlik.
    critical_threshold: Kritik eşik (0-1). Aşılınca ingestion duraklat.

Performance:
    psutil.virtual_memory() O(1), ~0.1ms.

Thread-Safety:
    Read-only; thread-safe.

**Methods:** 7

### `RAMMonitor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 56–76 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `warning()`, `info()`, `getenv()`, `float()`

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.usage_pct()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 79–83 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def usage_pct(self) -> float:
```

Mevcut RAM kullanım yüzdesi (0-1).

**Calls:** `virtual_memory()`

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.available_gb()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 86–90 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def available_gb(self) -> float:
```

Kullanılabilir RAM (GB).

**Calls:** `virtual_memory()`

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.is_high()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 92–94 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `main()`, `run()` |

**Signature:**
```python
def is_high(self) -> bool:
```

RAM kullanımı yüksek eşiği aştı mı?

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.is_critical()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 96–98 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def is_critical(self) -> bool:
```

RAM kullanımı kritik eşiği aştı mı?

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.relieve_pressure()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 100–134 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `main()`, `run()` |

**Signature:**
```python
def relieve_pressure(self) -> dict:
```

RAM basıncını azalt: GC + CUDA cache temizle.

Returns:
    Dict: İşlem öncesi/sonrası RAM durumu.

**Calls:** `synchronize()`, `memory_allocated()`, `collect()`, `is_available()`, `round()`, `empty_cache()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`


### `RAMMonitor.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ram_monitor.py` |
| **Line** | 136–152 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict:
```

RAM sağlık durumu.

**Calls:** `round()`

**Imports:** `gc`, `logging`, `os`, `psutil`, `torch`

