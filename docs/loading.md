# loading.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/components/loading.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `reflex`
- `reflex_ui.styles.COLORS`

## Functions

### `loading_spinner()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/loading.py` |
| **Line** | 17–43 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `admin_page()`, `health_page()`, `dashboard_page()` |

**Signature:**
```python
def loading_spinner(message: str = "Yukleniyor...") -> rx.Component:
```

Yuklenme animasyonu bileseni.

Donen spinner + mesaj gosterir.

Args:
    message: Spinner altinda gosterilecek mesaj.

Returns:
    rx.Component: Centered spinner + metin.

**Calls:** `spinner()`, `text()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`

