# realtime_ingest.py
**Path:** `/home/gm/_rag_system_pro/realtime_ingest.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 22

---

## Imports

- `async_pipeline.AsyncEmbeddingPipeline`
- `async_pipeline.CancellationToken`
- `async_pipeline.ProgressReport`
- `asyncio`
- `dataclasses.asdict`
- `dataclasses.dataclass`
- `datetime.datetime`
- `fastapi.WebSocket`
- `fastapi.WebSocketDisconnect`
- `json`
- `logging`
- `os`
- `sys`
- `time`
- `typing.Any`

## Class: `RealtimeIngestionTracker`

WebSocket uzerinden gercek zamanli ingestion izleme.

Her WebSocket baglantisi icin ayri bir instance olusturulur.
Async pipeline'i calistirir ve ilerlemeyi WebSocket uzerinden
stream eder.

Kullanim:
    tracker = RealtimeIngestionTracker()
    await tracker.handle_websocket(websocket)

Attributes:
    websocket: FastAPI WebSocket objesi.
    pipeline: AsyncEmbeddingPipeline instance'i.
    token: CancellationToken (durdurma kontrolu).
    is_running: Pipeline calisiyor mu.

Thread-Safety:

**Methods:** 16

### `RealtimeIngestionTracker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 176–181 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker.get_connection_count()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 184–186 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `_cmd_status()`, `_cleanup()` |

**Signature:**
```python
def get_connection_count(cls) -> int:
```

Aktif WebSocket baglanti sayisini dondur.

**Calls:** `len()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker.is_connection_allowed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 189–191 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()` |

**Signature:**
```python
def is_connection_allowed(cls) -> bool:
```

Yeni baglantiya izin var mi?

**Calls:** `len()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker.handle_websocket()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 197–259 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `ingest_websocket()` |

**Signature:**
```python
async def handle_websocket(self, websocket: WebSocket) -> None:
```

WebSocket baglantisini yonet.

Istemciden komutlari alir, pipeline'i calistirir,
sonuclari stream eder.

Args:
    websocket: FastAPI WebSocket objesi.

Akis:
    1. Baglantiyi kabul et
    2. Istemci komutlarini bekle
    3. "start" -> pipeline baslat
    4. "stop" -> pipeline durdur
    5. Baglanti kapaninca temizlik yap

Raises:
    WebSocketDisconnect: Istemci baglantiyi kestiginde.

**Calls:** `accept()`, `loads()`, `str()`, `close()`, `from_json()`, `error()`, `_cleanup()`, `get_connection_count()`, `_send_error()`, `_handle_command()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._handle_command()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 265–276 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `handle_websocket()` |

**Signature:**
```python
async def _handle_command(self, command: WSCommand) -> None:
```

WebSocket komutunu isle.

Args:
    command: Validasyon yapilmis WSCommand.

**Calls:** `_cmd_status()`, `_cmd_start()`, `_cmd_stop()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._cmd_start()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 278–302 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_handle_command()` |

**Signature:**
```python
async def _cmd_start(self, command: WSCommand) -> None:
```

Ingestion pipeline'ini baslat.

Args:
    command: Start komutu (doc_type, max_docs, use_onnx).

**Calls:** `_send_error()`, `create_task()`, `CancellationToken()`, `_run_pipeline()`, `_send_info()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._cmd_stop()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 304–313 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_handle_command()` |

**Signature:**
```python
async def _cmd_stop(self) -> None:
```

Calisan pipeline'i durdur.

**Calls:** `cancel()`, `_send_info()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._cmd_status()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 315–321 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_handle_command()` |

**Signature:**
```python
async def _cmd_status(self) -> None:
```

Mevcut durum bilgisini gonder.

**Calls:** `_send_message()`, `get_connection_count()`, `WSMessage()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._run_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 327–372 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `_cmd_start()` |

**Signature:**
```python
async def _run_pipeline(
```

Async pipeline'i calistir ve ilerlemeyi stream et.

Args:
    doc_type: Dokuman tipi filtresi.
    max_docs: Maksimum dokuman sayisi.

**Calls:** `type()`, `_send_complete()`, `error()`, `_send_error()`, `process_stream()`, `_send_progress()`, `AsyncEmbeddingPipeline()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_progress()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 378–388 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_run_pipeline()` |

**Signature:**
```python
async def _send_progress(self, report: ProgressReport) -> None:
```

Ilerleme raporunu gonder.

Args:
    report: Pipeline ilerleme raporu.

**Calls:** `to_dict()`, `to_json()`, `WSMessage()`, `_send_raw()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_complete()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 390–405 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_run_pipeline()` |

**Signature:**
```python
async def _send_complete(self, status: str, message: str) -> None:
```

Tamamlanma mesajini gonder.

Args:
    status: Tamamlanma durumu (completed/cancelled).
    message: Durum mesaji.

**Calls:** `time()`, `to_json()`, `WSMessage()`, `_send_raw()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_error()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 407–417 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `_cmd_start()`, `_run_pipeline()` |

**Signature:**
```python
async def _send_error(self, message: str) -> None:
```

Hata mesajini gonder.

Args:
    message: Hata mesaji (PII icermez).

**Calls:** `to_json()`, `WSMessage()`, `_send_raw()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_info()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 419–429 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `_cmd_start()`, `_cmd_stop()` |

**Signature:**
```python
async def _send_info(self, message: str) -> None:
```

Bilgi mesajini gonder.

Args:
    message: Bilgi mesaji.

**Calls:** `to_json()`, `WSMessage()`, `_send_raw()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_message()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 431–437 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_cmd_status()` |

**Signature:**
```python
async def _send_message(self, msg: WSMessage) -> None:
```

WSMessage gonder.

Args:
    msg: Gonderilecek mesaj.

**Calls:** `to_json()`, `_send_raw()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._send_raw()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 439–457 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_send_progress()`, `_send_complete()`, `_send_error()`, `_send_info()`, `_send_message()` |

**Signature:**
```python
async def _send_raw(self, text: str) -> None:
```

Raw text mesaj gonder.

Args:
    text: JSON string.

Security:
    Mesaj boyutu 1MB ile sinirlidir.

**Calls:** `encode()`, `len()`, `debug()`, `warning()`, `send_text()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `RealtimeIngestionTracker._cleanup()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 463–498 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `handle_websocket()` |

**Signature:**
```python
async def _cleanup(self) -> None:
```

Baglanti kapaninca kaynaklari temizle.

Side Effects:
    - Pipeline iptal edilir.
    - WebSocket baglantisi listeden cikarilir.

**Calls:** `close()`, `done()`, `discard()`, `get_connection_count()`, `wait_for()`, `debug()`, `cancel()`, `info()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


## Class: `WSCommand`

WebSocket istemci komutu.

Attributes:
    action: Komut tipi (start/stop/status).
    doc_type: Dokuman tipi filtresi (start icin).
    max_docs: Maksimum dokuman sayisi (start icin).
    use_onnx: ONNX embedder kullan (start icin).

Validasyon:
    action zorunludur ve start/stop/status olmalidir.

**Methods:** 1

### `WSCommand.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 84–115 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, data: dict[str, Any]) -> "WSCommand":
```

JSON dict'ten WSCommand olustur.

Args:
    data: JSON parse edilmis dict.

Returns:
    WSCommand: Validasyon yapilmis komut.

Raises:
    ValueError: Gecersiz komut.

**Calls:** `ValueError()`, `get()`, `int()`, `lower()`, `bool()`, `cls()`, `strip()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


## Class: `WSMessage`

WebSocket sunucu mesaji.

Attributes:
    type: Mesaj tipi (progress/complete/error/info).
    data: Mesaj icerigi.
    timestamp: ISO 8601 formatinda zaman.

**Methods:** 2

### `WSMessage.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 132–135 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __post_init__(self) -> None:
```

**Calls:** `utcnow()`, `isoformat()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`


### `WSMessage.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/realtime_ingest.py` |
| **Line** | 137–139 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_send_progress()`, `_send_complete()`, `_send_error()`, `_send_info()`, `_send_message()`, `to_json()` |

**Signature:**
```python
def to_json(self) -> str:
```

JSON string'e cevir.

**Calls:** `dumps()`, `asdict()`

**Imports:** `asyncio`, `json`, `logging`, `os`, `sys`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`

