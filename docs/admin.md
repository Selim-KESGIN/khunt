# admin.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 12

---

## Imports

- `reflex`
- `reflex_ui.components.loading.loading_spinner`
- `reflex_ui.styles.CARD_STYLE`
- `reflex_ui.styles.COLORS`
- `requests`

## Functions

### `admin_page()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 157–364 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def admin_page() -> rx.Component:
```

Admin paneli sayfasi.

**Calls:** `text()`, `box()`, `spacer()`, `select_doc()`, `heading()`, `select()`, `fragment()`, `delete_doc()`, `button()`, `to()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


## Class: `AdminState`

Admin paneli durum yonetimi.

**Methods:** 10

### `AdminState.load_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 36–51 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `save_doc()` |

**Signature:**
```python
def load_documents(self) -> None:
```

Dokuman listesini API'den yukle.

**Calls:** `str()`, `get()`, `json()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.select_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 53–61 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `admin_page()` |

**Signature:**
```python
def select_doc(self, doc: dict) -> None:
```

Dokuman sec ve detay goster.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.load_versions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 63–78 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def load_versions(self) -> None:
```

Secili dokumanin versiyon gecmisini yukle.

**Calls:** `str()`, `get()`, `json()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.save_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 80–109 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def save_doc(self) -> None:
```

Dokuman kaydet (create/update).

**Calls:** `post()`, `put()`, `load_documents()`, `str()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.delete_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 111–124 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `admin_page()` |

**Signature:**
```python
def delete_doc(self, doc_id: str) -> None:
```

Dokuman sil.

**Calls:** `delete()`, `str()`, `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.new_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 126–134 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def new_doc(self) -> None:
```

Yeni dokuman formu ac.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.close_form()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 136–138 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def close_form(self) -> None:
```

Formu kapat.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.set_doc_title()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 140–142 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_doc_title(self, title: str) -> None:
```

Set doc title.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.set_doc_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 144–146 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_doc_text(self, text: str) -> None:
```

Set doc text.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`


### `AdminState.set_doc_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/admin.py` |
| **Line** | 148–150 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_doc_type(self, doc_type: str) -> None:
```

Set doc type.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `requests`, `requests`, `requests`, `requests`

