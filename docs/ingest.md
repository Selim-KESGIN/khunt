# ingest.py
**Path:** `/home/gm/_rag_system_pro/api/routes/ingest.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `api.api_dependencies.*`
- `api.api_exceptions.*`
- `api.api_models.*`
- `config.get_config`
- `fastapi.APIRouter`
- `fastapi.WebSocket`
- `logging`
- `realtime_ingest.RealtimeIngestionTracker`
- `reflex_ui.backend.RAGBackend`
- `time`

## Functions

### `start_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/ingest.py` |
| **Line** | 19–57 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def start_ingest(request: IngestRequest) -> IngestResponse:
```

Ingestion pipeline'ini baslat.

Mevcut dokumanlari isleyerek embedding olusturur ve
Qdrant'a yukler.

Args:
    request: Ingestion parametreleri.

Returns:
    IngestResponse: Islem sonucu.

Note:
    Bu endpoint async olarak calisir; arka planda ingestion
    baslatir. Tamamlanma durumu /ingest/status ile kontrol edilir.

**Calls:** `post()`, `str()`, `error()`, `get_config()`, `int()`, `IngestResponse()`, `time()`, `info()`, `PipelineError()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.WebSocket`, `realtime_ingest.RealtimeIngestionTracker`


### `ingest_status()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/ingest.py` |
| **Line** | 66–99 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def ingest_status() -> IngestStatusResponse:
```

Ingestion durumunu getir.

Returns:
    IngestStatusResponse: Outbox/DLQ istatistikleri.

**Calls:** `str()`, `get()`, `RAGBackend()`, `error()`, `IngestStatusResponse()`, `get_ingestion_stats()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.WebSocket`, `realtime_ingest.RealtimeIngestionTracker`


### `ingest_websocket()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/ingest.py` |
| **Line** | 107–138 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def ingest_websocket(websocket: WebSocket) -> None:
```

Gercek zamanli ingestion WebSocket endpoint'i.

Istemci baglandiginda async pipeline'i calistirir ve
ilerlemeyi JSON mesajlari olarak stream eder.

Protokol (Istemci -> Sunucu):
    {"action": "start", "doc_type": "kanun", "max_docs": 100}
    {"action": "stop"}
    {"action": "status"}

Protokol (Sunucu -> Istemci):
    {"type": "progress", "data": {"stage": "chunking", "processed": 5, ...}}
    {"type": "complete", "data": {"status": "completed", ...}}
    {"type": "error", "data": {"message":

**Calls:** `handle_websocket()`, `websocket()`, `RealtimeIngestionTracker()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.WebSocket`, `realtime_ingest.RealtimeIngestionTracker`

