# status_badge.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/components/status_badge.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `reflex`
- `reflex_ui.styles.STATUS_STYLES`

## Functions

### `status_badge()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/status_badge.py` |
| **Line** | 22–82 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `_component_card()`, `health_page()`, `ingest_page()` |

**Signature:**
```python
def status_badge(status: rx.Var[str], label: str | None = None) -> rx.Component:
```

Durum rozeti bileseni.

Verilen durum stringine gore renkli bir badge render eder.
Taninmayan durumlar icin varsayilan (gri) stil kullanilir.

Args:
    status: Durum stringi (Var).
        Desteklenen: "ok", "warning", "critical", "info",
                     "idle", "running", "completed", "failed".
    label: Opsiyonel gosterim etiketi; None ise status
           degerinin buyuk harfli hali gosterilir.

Returns:
    rx.Component: rx.Badge bileseni.

Ornekler:
    status_badge("ok")

**Calls:** `match()`, `to()`, `badge()`

**Imports:** `reflex`, `reflex_ui.styles.STATUS_STYLES`

