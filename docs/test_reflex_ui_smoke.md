# test_reflex_ui_smoke.py
**Path:** `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `ast`
- `os`
- `unittest`

## Functions

### `_read()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 17–19 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_search_endpoint_exists()`, `test_rag_endpoint_exists()`, `test_rag_chat_endpoint_exists()`, `test_rag_stream_endpoint_exists()`, `test_health_endpoint_exists()`, `test_metrics_prometheus_endpoint_exists()`, `test_documents_crud_endpoints()`, `test_ingest_endpoint_exists()` |

**Signature:**
```python
def _read(rel_path: str) -> str:
```

**Calls:** `open()`, `read()`, `join()`

**Imports:** `ast`, `os`, `unittest`


## Class: `TestReflexUISmoke`

Reflex UI temel yapi testleri.

**Methods:** 6

### `TestReflexUISmoke.test_main_module_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 25–30 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_main_module_exists(self):
```

reflex_ui.py ana modul var.

**Calls:** `exists()`, `join()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`


### `TestReflexUISmoke.test_pages_module_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 32–37 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pages_module_exists(self):
```

pages/search.py modul var.

**Calls:** `exists()`, `join()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`


### `TestReflexUISmoke.test_state_class_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 39–42 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_state_class_exists(self):
```

State sinifi tanimli.

**Calls:** `_read()`, `assertIn()`

**Imports:** `ast`, `os`, `unittest`


### `TestReflexUISmoke.test_search_state_var()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 44–52 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_search_state_var(self):
```

State'de search_query degiskeni var.

**Calls:** `_read()`, `hasattr()`, `walk()`, `fail()`, `isinstance()`, `lower()`, `parse()`

**Imports:** `ast`, `os`, `unittest`


### `TestReflexUISmoke.test_pages_module_has_routes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 54–60 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_pages_module_has_routes(self):
```

pages/search.py'de route fonksiyonlari var.

**Calls:** `_read()`, `assertTrue()`, `walk()`, `len()`, `isinstance()`, `startswith()`, `parse()`

**Imports:** `ast`, `os`, `unittest`


### `TestReflexUISmoke.test_no_syntax_errors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reflex_ui/test_reflex_ui_smoke.py` |
| **Line** | 62–72 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_no_syntax_errors(self):
```

Tum .py dosyalari syntax hatasi icermez.

**Calls:** `read()`, `join()`, `open()`, `walk()`, `fail()`, `endswith()`, `parse()`

**Imports:** `ast`, `os`, `unittest`

