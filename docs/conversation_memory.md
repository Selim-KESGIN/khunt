# conversation_memory.py
**Path:** `/home/gm/_rag_system_pro/conversation_memory.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 11

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`
- `logging`
- `time`

## Class: `ConversationMemory`

Coklu turlu sohbet bellegi.

    Son N turu bellekte tutar; LLM prompt'una baglam olarak ekler.
    Thread-safe degil; her kullanici icin ayri instance kullanilmalidir.

    Kullanim:
        memory = ConversationMemory(max_turns=5)
        
        # Her turda
        memory.add_turn(soru, cevap)
        
        # LLM prompt'una baglam ekle
        context = memory.format_context()
        prompt = f"{context}

Yeni soru: {yeni_soru}"

**Methods:** 9

### `ConversationMemory.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 53–61 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, max_turns: int = 5) -> None:
```

Bellek baslat.

Args:
    max_turns: Tutulacak maksimum tur sayisi.
               Eski turlar otomatik silinir (FIFO).

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.add_turn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 63–76 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run_multi_turn()`, `from_list()`, `test_chat_session_storage_and_context()`, `test_session_manager_ttl()`, `add_episodic_turn()` |

**Signature:**
```python
def add_turn(self, user_message: str, assistant_message: str) -> None:
```

Yeni tur ekle.

Args:
    user_message: Kullanici sorusu.
    assistant_message: Asistan cevabi.

**Calls:** `debug()`, `Turn()`, `append()`, `len()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.format_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 78–94 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run_multi_turn()` |

**Signature:**
```python
def format_context(self) -> str:
```

Bellekteki turlari LLM prompt formatina donustur.

Returns:
    Formatted context string veya bos string (bellek bossa).

**Calls:** `enumerate()`, `append()`, `join()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.get_turns()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 96–101 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_chat_session_storage_and_context()` |

**Signature:**
```python
def get_turns(self) -> list[dict[str, str]]:
```

Tum turlari dict listesi olarak dondur.

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.clear()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 103–106 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clear_cache()`, `clear()`, `clear()`, `extract_legal_references()`, `clear_cache()`, `_clear_all()`, `clear()`, `unload()` |

**Signature:**
```python
def clear(self) -> None:
```

Belleği temizle.

**Calls:** `clear()`, `info()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.is_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 108–110 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def is_empty(self) -> bool:
```

Bellek bos mu?

**Calls:** `len()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.to_list()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 112–117 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_list(self) -> list[dict[str, Any]]:
```

Tum turlari serilestir (DB kaliciligi icin).

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.from_list()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 120–125 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def from_list(cls, turns: list[dict[str, Any]], max_turns: int = 5) -> "ConversationMemory":
```

Serilestirilmis listeden olustur.

**Calls:** `cls()`, `add_turn()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


### `ConversationMemory.__len__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/conversation_memory.py` |
| **Line** | 127–128 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __len__(self) -> int:
```

**Calls:** `len()`

**Imports:** `logging`, `time`, `dataclasses.dataclass`, `dataclasses.field`


## Class: `Turn`

Tek bir sohbet turu.

**Methods:** 0
