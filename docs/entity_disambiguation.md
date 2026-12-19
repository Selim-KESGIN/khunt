# entity_disambiguation.py
**Path:** `/home/gm/_rag_system_pro/memory/entity_disambiguation.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 8

---

## Imports

- `dataclasses.dataclass`
- `logging`
- `re`
- `uuid`

## Class: `CaseEntity`

Belirli bir davaya ait kisi/kurum/madde vb.

**Methods:** 1

### `CaseEntity.segment_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 25–27 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def segment_key(self) -> str:
```

Hafiza segmentasyon anahtari.

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`


## Class: `CaseSegmentedMemory`

Davaya (Case) gore izole edilmis hafiza.

**Methods:** 5

### `CaseSegmentedMemory.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 32–41 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, context_limit: int = 50) -> None:
```

Args:
    context_limit: Davaya ait son tutulacak maksimum entity guncelleme turn'u.

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`


### `CaseSegmentedMemory.set_active_case()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 43–47 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `add_entity()` |

**Signature:**
```python
def set_active_case(self, case_id: str) -> None:
```

Belirtilen davayi aktif hale getirir, gerekiyorsa baslatir.

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`


### `CaseSegmentedMemory.get_case_entities()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 49–59 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_case_isolation()`, `test_shared_entities()`, `test_context_window_limit()` |

**Signature:**
```python
def get_case_entities(self, case_id: str, include_shared: bool = True) -> list[CaseEntity]:
```

Sadece belirli case_id'ye ait entity'leri (ve opsiyonel paylasilanlari) getir.

**Calls:** `extend()`, `get()`

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`


### `CaseSegmentedMemory.add_entity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 61–81 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_case_isolation()`, `test_entity_type_tagging()`, `test_shared_entities()`, `test_same_entity_different_roles()`, `test_context_window_limit()` |

**Signature:**
```python
def add_entity(self, case_id: str, name: str, entity_type: str, role: str | None = None) -> CaseEntity:
```

Yeni bir entity'yi sadece ilgili davaya (case_id) ekler.

**Calls:** `CaseEntity()`, `pop()`, `len()`, `set_active_case()`, `append()`, `uuid4()`

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`


### `CaseSegmentedMemory.role_tagging()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/entity_disambiguation.py` |
| **Line** | 83–109 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_role_extraction()`, `test_same_entity_different_roles()` |

**Signature:**
```python
def role_tagging(self, text: str) -> str | None:
```

Metinden kisinin/entity'nin rolunu basit NLP/Regex ile cikarir.

**Calls:** `search()`, `lower()`, `items()`

**Imports:** `logging`, `re`, `uuid`, `dataclasses.dataclass`

