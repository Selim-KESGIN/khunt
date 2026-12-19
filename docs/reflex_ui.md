# reflex_ui.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/reflex_ui.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `reflex`
- `reflex_ui.components.sidebar.sidebar`
- `reflex_ui.pages.admin.admin_page`
- `reflex_ui.pages.dashboard.dashboard_page`
- `reflex_ui.pages.health.health_page`
- `reflex_ui.pages.ingest.ingest_page`
- `reflex_ui.pages.search.search_page`
- `reflex_ui.styles.COLORS`

## Functions

### `_mobile_header()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/reflex_ui.py` |
| **Line** | 44–97 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `layout()` |

**Signature:**
```python
def _mobile_header() -> rx.Component:
```

Mobil ekranlar icin ust header + hamburger menu.

5.6: lg alti ekranlarda sidebar gizlidir; bu header
ile navigasyon saglanir.

**Calls:** `trigger()`, `overlay()`, `content()`, `root()`, `text()`, `close()`, `box()`, `spacer()`, `portal()`, `link()`

**Imports:** `reflex`, `reflex_ui.components.sidebar.sidebar`, `reflex_ui.pages.admin.admin_page`, `reflex_ui.pages.dashboard.dashboard_page`, `reflex_ui.pages.health.health_page`, `reflex_ui.pages.ingest.ingest_page`, `reflex_ui.pages.search.search_page`, `reflex_ui.styles.COLORS`


### `layout()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/reflex_ui.py` |
| **Line** | 100–138 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def layout(content: rx.Component) -> rx.Component:
```

Ana sayfa layout'u.

Sol tarafta sidebar, sag tarafta icerik alani sunar.
Tum sayfalar bu layout icinde render edilir.

Args:
    content: Sayfa icerigi bileseni.

Returns:
    rx.Component: Sidebar + Content VStack (mobil) / HStack (desktop).

Responsive:
    - lg ve ustu: Sidebar sabit, icerik saga kayali
    - lg alti: Sidebar gizli, mobil header + drawer menu

**Calls:** `box()`, `sidebar()`, `hstack()`, `_mobile_header()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.components.sidebar.sidebar`, `reflex_ui.pages.admin.admin_page`, `reflex_ui.pages.dashboard.dashboard_page`, `reflex_ui.pages.health.health_page`, `reflex_ui.pages.ingest.ingest_page`, `reflex_ui.pages.search.search_page`, `reflex_ui.styles.COLORS`

