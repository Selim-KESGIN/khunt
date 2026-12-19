# health.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/pages/health.py`
**Functions:** 2 | **Classes:** 1
**Chunks:** 10

---

## Imports

- `reflex`
- `reflex_ui.backend.RAGBackend`
- `reflex_ui.components.loading.loading_spinner`
- `reflex_ui.components.status_badge.status_badge`
- `reflex_ui.styles.CARD_STYLE`
- `reflex_ui.styles.COLORS`

## Functions

### `_component_card()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 105–170 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `health_page()` |

**Signature:**
```python
def _component_card(name: rx.Var[str], data: rx.Var[dict]) -> rx.Component:
```

Tek bilesen saglik karti.

Args:
    name: Bilesen adi (PostgreSQL, Qdrant, vb.)
    data: Saglik verisi (status, response_time, details)

Returns:
    rx.Component: Bilesen karti HStack.

**Calls:** `fragment()`, `to()`, `text()`, `match()`, `box()`, `spacer()`, `status_badge()`, `cond()`, `hstack()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `health_page()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 173–295 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def health_page() -> rx.Component:
```

Saglik kontrolu sayfasi bileseni.

Returns:
    rx.Component: Health sayfasi VStack.

**Calls:** `fragment()`, `text()`, `_component_card()`, `to()`, `box()`, `spacer()`, `loading_spinner()`, `switch()`, `status_badge()`, `cond()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


## Class: `HealthState`

Saglik kontrolu durum yonetimi.

Attributes:
    report: Saglik raporu (dict).
    is_loading: Yuklenme durumu.
    error_message: Hata mesaji.
    last_check: Son kontrol zamani.
    auto_check: Otomatik kontrol acik/kapali.

**Methods:** 7

### `HealthState.check_health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 45–66 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `check_health()`, `health_endpoint()` |

**Signature:**
```python
def check_health(self) -> None:
```

Saglik kontrolu yap.

**Calls:** `get()`, `str()`, `check_health()`, `RAGBackend()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.toggle_auto_check()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 68–70 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def toggle_auto_check(self) -> None:
```

Otomatik kontrolu ac/kapat.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.ok_count()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 73–75 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def ok_count(self) -> int:
```

OK durumundaki bilesen sayisi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.warning_count()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 78–80 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def warning_count(self) -> int:
```

Uyari durumundaki bilesen sayisi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.critical_count()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 83–85 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def critical_count(self) -> int:
```

Kritik durumundaki bilesen sayisi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.component_list()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 88–90 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def component_list(self) -> list[list]:
```

Bilesen listesi (isim ve detaylar).

**Calls:** `get()`, `items()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`


### `HealthState.component_status_color()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/health.py` |
| **Line** | 92–98 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def component_status_color(self, status: str) -> str:
```

Durum stringine gore renk dondur.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.components.status_badge.status_badge`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.backend.RAGBackend`

