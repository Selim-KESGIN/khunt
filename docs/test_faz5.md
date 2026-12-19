# test_faz5.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz5.py`
**Functions:** 0 | **Classes:** 6
**Chunks:** 23

---

## Imports

- `ast`
- `unittest`

## Class: `TestFaz5AdminPage`

5.5: Admin paneli.

**Methods:** 5

### `TestFaz5AdminPage.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 82–85 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `read()`, `parse()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5AdminPage.test_admin_state_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 87–91 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_admin_state_class(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `unittest`


### `TestFaz5AdminPage.test_crud_methods()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 93–101 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_crud_methods(self):
```

**Calls:** `assertIn()`, `walk()`, `isinstance()`, `set()`, `add()`

**Imports:** `ast`, `unittest`


### `TestFaz5AdminPage.test_versions_display()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 103–105 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_versions_display(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestFaz5AdminPage.test_admin_route()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 107–110 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_admin_route(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


## Class: `TestFaz5IngestPage`

5.4: Ingestion DLQ dashboard.

**Methods:** 3

### `TestFaz5IngestPage.test_dlq_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 56–60 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_dlq_state(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5IngestPage.test_retry_button()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 62–66 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_retry_button(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5IngestPage.test_load_dlq_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 68–75 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_load_dlq_method(self):
```

**Calls:** `read()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `unittest`


## Class: `TestFaz5Responsive`

5.6: Mobil uyumluluk.

**Methods:** 3

### `TestFaz5Responsive.test_mobile_header()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 126–129 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_mobile_header(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5Responsive.test_hamburger_menu()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 131–134 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_hamburger_menu(self):
```

**Calls:** `assertIn()`, `read()`, `lower()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5Responsive.test_responsive_display()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 136–140 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_responsive_display(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


## Class: `TestFaz5SearchPage`

5.1: Reflex UI + RAG entegrasyonu.

**Methods:** 3

### `TestFaz5SearchPage.test_rag_answer_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 19–23 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_answer_state(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5SearchPage.test_api_v1_rag_call()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 25–28 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_api_v1_rag_call(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5SearchPage.test_doc_type_filter_extended()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 30–34 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_doc_type_filter_extended(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


## Class: `TestFaz5SearchResult`

5.2: Arama sonuclari gorsellestirme.

**Methods:** 2

### `TestFaz5SearchResult.test_legal_refs_badge()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 40–44 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_legal_refs_badge(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestFaz5SearchResult.test_score_progress_bar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 46–50 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_score_progress_bar(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


## Class: `TestFaz5Sidebar`

5.5: Sidebar admin menu.

**Methods:** 1

### `TestFaz5Sidebar.test_admin_nav_item()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz5.py` |
| **Line** | 116–120 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_admin_nav_item(self):
```

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`

