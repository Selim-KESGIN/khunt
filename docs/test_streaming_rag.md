# test_streaming_rag.py
**Path:** `/home/gm/_rag_system_pro/tests/test_streaming_rag.py`
**Functions:** 18 | **Classes:** 0
**Chunks:** 18

---

## Imports

- `asyncio`
- `httpx`
- `json`
- `time`
- `typing.Any`

## Functions

### `_collect_sse_events()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 27–53 |
| **Type** | function |
| **Complexity** | 7  |
| **Called by** | `test_stream_basic()`, `test_stream_has_content()`, `test_stream_sources_event()`, `test_stream_done_has_latency()`, `test_stream_content_coherence()`, `test_stream_no_results()`, `test_stream_special_characters()`, `test_stream_long_query()` |

**Signature:**
```python
async def _collect_sse_events(query: str, timeout: float = LLM_TIMEOUT) -> list[dict[str, Any]]:
```

SSE stream'i tuket, tum event'leri topla.

**Calls:** `aiter_bytes()`, `loads()`, `get()`, `startswith()`, `decode()`, `AsyncClient()`, `len()`, `stream()`, `split()`, `append()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `_stream_with_timing()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 56–91 |
| **Type** | function |
| **Complexity** | 9 ⚠️ |
| **Called by** | `test_stream_ttfb()`, `test_stream_total_latency()`, `test_stream_multiple_chunks()`, `test_stream_benchmark()` |

**Signature:**
```python
async def _stream_with_timing(query: str) -> tuple[float, float, int, list[str], list[dict]]:
```

Stream et, TTFB + total sure + chunk sayisi + chunk iceriklerini dondur.

**Calls:** `aiter_bytes()`, `loads()`, `get()`, `startswith()`, `time()`, `decode()`, `AsyncClient()`, `len()`, `stream()`, `split()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_basic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 98–107 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_stream_basic():
```

Temel streaming: event turleri dogru olmali.

**Calls:** `run()`, `_collect_sse_events()`, `any()`, `get()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_has_content()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 110–116 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_has_content():
```

Stream en az bir icerik chunk'i icermeli.

**Calls:** `join()`, `get()`, `run()`, `len()`, `_collect_sse_events()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_sources_event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 119–125 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_sources_event():
```

Sources event'i kaynak listesi icermeli.

**Calls:** `get()`, `next()`, `run()`, `len()`, `_collect_sse_events()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_done_has_latency()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 128–134 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_done_has_latency():
```

Done event'i latency_ms icermeli.

**Calls:** `run()`, `_collect_sse_events()`, `get()`, `next()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_ttfb()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 141–144 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_ttfb():
```

TTFB (ilk byte suresi) 15 saniyeden kisa olmali.

**Calls:** `run()`, `_stream_with_timing()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_total_latency()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 147–150 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_total_latency():
```

Toplam stream suresi 60 saniyeden kisa olmali.

**Calls:** `run()`, `_stream_with_timing()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_multiple_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 153–156 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_multiple_chunks():
```

Stream birden fazla chunk icermeli.

**Calls:** `run()`, `_stream_with_timing()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_content_coherence()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 163–178 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_content_coherence():
```

Stream icerigi anlamli cumleler icermeli.

**Calls:** `any()`, `join()`, `get()`, `run()`, `len()`, `lower()`, `_collect_sse_events()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_empty_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 185–196 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_empty_query():
```

Bos sorgu reddedilmeli (422).

**Calls:** `run()`, `AsyncClient()`, `_test()`, `post()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_no_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 199–206 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def test_stream_no_results():
```

Anlamsiz sorguda 'kaynak bulunamadi' mesaji donmeli.

**Calls:** `join()`, `get()`, `run()`, `len()`, `lower()`, `_collect_sse_events()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_client_disconnect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 213–228 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_client_disconnect():
```

Client baglantiyi kesince stream duzgun sonlanmali.

**Calls:** `aiter_bytes()`, `run()`, `AsyncClient()`, `_test()`, `len()`, `stream()`, `__anext__()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_benchmark()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 235–261 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_stream_benchmark():
```

5 sorguda ortalama TTFB ve total sure.

**Calls:** `min()`, `run()`, `sum()`, `max()`, `len()`, `print()`, `append()`, `_stream_with_timing()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_special_characters()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 268–273 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_special_characters():
```

Ozel karakterli sorgu.

**Calls:** `run()`, `_collect_sse_events()`, `get()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_long_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 276–287 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_stream_long_query():
```

Uzun sorgu (100+ karakter).

**Calls:** `run()`, `_collect_sse_events()`, `any()`, `get()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_response_content_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 290–304 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_response_content_type():
```

Response content-type text/event-stream olmali.

**Calls:** `get()`, `run()`, `AsyncClient()`, `_test()`, `stream()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`


### `test_stream_cache_headers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_streaming_rag.py` |
| **Line** | 307–321 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stream_cache_headers():
```

Cache-Control ve Connection header'lari dogru olmali.

**Calls:** `get()`, `run()`, `AsyncClient()`, `_test()`, `lower()`, `stream()`, `dict()`

**Imports:** `asyncio`, `json`, `time`, `typing.Any`, `httpx`

