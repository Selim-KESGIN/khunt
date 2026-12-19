# sidebar.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/components/sidebar.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `reflex`
- `reflex_ui.styles.COLORS`

## Functions

### `_nav_item()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/sidebar.py` |
| **Line** | 18–52 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `sidebar()` |

**Signature:**
```python
def _nav_item(label: str, icon: str, route: str, current_route: str) -> rx.Component:
```

Tek bir navigasyon ogesi.

Args:
    label: Gosterilecek metin.
    icon: Emoji veya ikon karakteri.
    route: Yonlendirilecek rota.
    current_route: Su anki aktif rota (highlight icin).

Returns:
    rx.Component: Tiklanabilir navigasyon ogesi.

**Calls:** `hstack()`, `cond()`, `text()`, `link()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`


### `sidebar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/sidebar.py` |
| **Line** | 55–124 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `layout()` |

**Signature:**
```python
def sidebar(current_route: str = "/") -> rx.Component:
```

Navigasyon sidebar bileseni.

    Sol tarafta sabit duran, sayfa gecislerini saglayan
navigasyon cubugu. Logo, menu ogeleri ve alt bilgi icerir.

    Args:
        current_route: Su anki aktif rota; ilgili menu
ogesini highlight eder.

    Returns:
        rx.Component: Sidebar Container bileseni.

    Layout:
        - Ust: Logo ve baslik
        - Orta: Menu ogeleri (arama, ingest, dashboard, health)
        - Alt: Surum bilgisi

    Responsive:
        Mobil ekranlarda (md alti) gizlenir; ham

**Calls:** `text()`, `box()`, `spacer()`, `hstack()`, `_nav_item()`, `divider()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`

