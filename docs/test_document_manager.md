# test_document_manager.py
**Path:** `/home/gm/_rag_system_pro/tests/test_document_manager.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 15

---

## Imports

- `api.api_exceptions.DatabaseError`
- `api.api_exceptions.NotFoundError`
- `api.api_exceptions.ValidationError`
- `document_manager.Document`
- `document_manager.DocumentManager`
- `os`
- `pytest`
- `sys`

## Class: `TestDocumentManager`

DocumentManager test sinifi.

**Methods:** 14

### `TestDocumentManager._create_dm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 34–48 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def _create_dm(self, tmp_path) -> "DocumentManager":
```

Gecici DB ile DocumentManager olustur.

Args:
    tmp_path: Pytest gecici dizin.

Returns:
    DocumentManager: Gecici DB'ye bagli manager.

**Calls:** `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_create_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 50–75 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_create_document(self, tmp_path) -> None:
```

Dokuman olusturulabilmeli.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Olusturulamazsa.

**Calls:** `isinstance()`, `create()`, `skip()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_create_validation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 77–98 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_create_validation(self, tmp_path) -> None:
```

Bos alanlarla dokuman olusturulmamali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Validasyon calismazsa.

**Calls:** `raises()`, `create()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_create_invalid_doc_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 100–121 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_create_invalid_doc_type(self, tmp_path) -> None:
```

Gecersiz doc_type kabul edilmemeli.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Validasyon calismazsa.

**Calls:** `raises()`, `create()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_get_document_not_found()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 123–141 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_get_document_not_found(self, tmp_path) -> None:
```

Bulunamayan dokuman icin NotFoundError firlatmali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Exception firlatilmazsa.

**Calls:** `raises()`, `get()`, `skip()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_update_validation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 143–161 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_update_validation(self, tmp_path) -> None:
```

Guncelleme bos alanlarla atlanmali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Bos guncelleme basarisiz olursa.

**Calls:** `update()`, `skip()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_delete_not_found()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 163–181 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_delete_not_found(self, tmp_path) -> None:
```

Bulunamayan dokuman silinirken NotFoundError firlatmali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Exception firlatilmazsa.

**Calls:** `delete()`, `raises()`, `skip()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_get_suggestions_short_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 183–197 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_suggestions_short_query(self, tmp_path) -> None:
```

Kisa sorgu bos liste donmeli.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Bos liste donmezse.

**Calls:** `isinstance()`, `get_suggestions()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_get_suggestions_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 200–214 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_suggestions_empty(self, tmp_path) -> None:
```

Bos sorgu bos liste donmeli.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Bos liste donmezse.

**Calls:** `get_suggestions()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_search_advanced_params()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 216–237 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_advanced_params(self, tmp_path) -> None:
```

Gelismis arama gecerli sonuc donmeli.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Sonuc gecersizse.

**Calls:** `isinstance()`, `search_advanced()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_document_dataclass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 239–258 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_dataclass(self) -> None:
```

Document dataclass dogru calismali.

Raises:
    AssertionError: Dataclass calismazsa.

**Calls:** `Document()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_document_to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 260–281 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_document_to_dict(self) -> None:
```

Document.to_dict() calismali.

Raises:
    AssertionError: Dict donusumu calismazsa.

**Calls:** `to_dict()`, `Document()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_batch_create_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 283–298 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_batch_create_empty(self, tmp_path) -> None:
```

Bos liste ile batch_create basarili olmali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Bos liste basarisiz olursa.

**Calls:** `batch_create()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`


### `TestDocumentManager.test_batch_delete_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_document_manager.py` |
| **Line** | 300–314 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_batch_delete_empty(self, tmp_path) -> None:
```

Bos liste ile batch_delete basarili olmali.

Args:
    tmp_path: Pytest gecici dizin.

Raises:
    AssertionError: Bos liste basarisiz olursa.

**Calls:** `batch_delete()`, `DocumentManager()`

**Imports:** `os`, `sys`, `pytest`, `document_manager.DocumentManager`, `api.api_exceptions.DatabaseError`, `document_manager.DocumentManager`, `api.api_exceptions.ValidationError`, `document_manager.DocumentManager`

