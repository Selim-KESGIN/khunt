# session_manager.py
**Path:** `/home/gm/_rag_system_pro/memory/session_manager.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `llm_service.LLMService`
- `logging`
- `re`
- `time`
- `typing.Any`
- `uuid`

## Class: `SemanticSessionManager`

Oturum yonetimini saglayan sinif.

**Methods:** 6

### `SemanticSessionManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 18–25 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, inactivity_timeout_sec: int = 300) -> None:
```

Args:
    inactivity_timeout_sec: Son mesaj uzerinden bu kadar saniye gecerse session resetlenir.

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `SemanticSessionManager._get_current_time()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 27–28 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_or_create_session()`, `update_activity()`, `check_triggers()` |

**Signature:**
```python
def _get_current_time(self) -> float:
```

**Calls:** `time()`

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `SemanticSessionManager.get_or_create_session()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 30–41 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `update_activity()` |

**Signature:**
```python
def get_or_create_session(self, user_id: str) -> dict[str, Any]:
```

Kullanici icin aktif bir oturum doner veya yeni olusturur.

**Calls:** `_get_current_time()`, `uuid4()`

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `SemanticSessionManager.update_activity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 43–47 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_drift_trigger()`, `test_user_reset()`, `test_inactivity_timeout()`, `test_session_archive_and_summary()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def update_activity(self, user_id: str, message: str) -> None:
```

Kullanicinin son aktivitesini gunceller ve mesaji kaydeder.

**Calls:** `_get_current_time()`, `get_or_create_session()`, `append()`

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `SemanticSessionManager.check_triggers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 49–79 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `test_drift_trigger()`, `test_user_reset()`, `test_inactivity_timeout()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def check_triggers(self, user_id: str, message: str, is_topic_drift: bool = False) -> bool:
```

Yeni session acilmasi icin bir tetikleyici var mi kontrol eder.

Returns:
    bool: Eger yeni session acilmasi (eskinin arsivlenmesi) gerekiyorsa True.

**Calls:** `search()`, `_get_current_time()`, `lower()`, `info()`

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `SemanticSessionManager.archive_session()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/session_manager.py` |
| **Line** | 81–115 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_session_archive_and_summary()`, `test_full_memory_pipeline()`, `test_archive_trigger()` |

**Signature:**
```python
def archive_session(self, user_id: str) -> dict[str, Any] | None:
```

Mevcut oturumu kapatir, ozetini cikarir ve arsivler.

**Calls:** `join()`, `info()`, `error()`, `generate()`, `pop()`, `LLMService()`, `append()`

**Imports:** `logging`, `re`, `time`, `uuid`, `typing.Any`, `llm_service.LLMService`

