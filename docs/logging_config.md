# logging_config.py
**Path:** `/home/gm/_rag_system_pro/logging_config.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `json`
- `logging`
- `logging.handlers.RotatingFileHandler`
- `os`
- `pathlib.Path`
- `structlog`
- `sys`

## Functions

### `configure_logging()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/logging_config.py` |
| **Line** | 34–104 |
| **Type** | function |
| **Complexity** | 7  |

**Signature:**
```python
def configure_logging() -> None:
```

Merkezi loglama yapilandirmasi.

LOG_FILE ayarlanmissa RotatingFileHandler ile log rotation
saglanir (10MB x 5 dosya). Ayarlanmamissa stdout.

Side Effects:
    logging ve structlog yapilandirilir.

**Calls:** `getLogger()`, `upper()`, `append()`, `Path()`, `UnicodeDecoder()`, `JSONRenderer()`, `_JsonFormatter()`, `LoggerFactory()`, `StackInfoRenderer()`, `getattr()`

**Imports:** `json`, `logging`, `os`, `sys`, `logging.handlers.RotatingFileHandler`, `pathlib.Path`, `structlog`


## Class: `_JsonFormatter`

JSON formatli log kaydi.

Elasticsearch/Loki uyumlu structured logging.

**Methods:** 1

### `_JsonFormatter.format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/logging_config.py` |
| **Line** | 113–138 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `run_stream()`, `run_multi_turn()`, `listen_pg_notify()`, `create()`, `get()`, `update()`, `delete()`, `search_advanced()` |

**Signature:**
```python
def format(self, record: logging.LogRecord) -> str:
```

**Calls:** `formatTime()`, `items()`, `formatException()`, `dumps()`, `getMessage()`

**Imports:** `json`, `logging`, `os`, `sys`, `logging.handlers.RotatingFileHandler`, `pathlib.Path`, `structlog`

