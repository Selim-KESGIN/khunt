# progress.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/components/progress.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `reflex`
- `reflex_ui.styles.COLORS`

## Functions

### `progress_bar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/progress.py` |
| **Line** | 18–65 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `ingest_page()` |

**Signature:**
```python
def progress_bar(
```

Ilerleme cubugu bileseni.

Args:
    percentage: Tamamlanma yuzdesi (0-100 arasi).
    label: Cubuk ustunde gosterilecek etiket.
    color: Cubuk rengi; bos ise varsayilan (accent) kullanilir.

Returns:
    rx.Component: Ilerleme cubugu VStack.

**Calls:** `fragment()`, `text()`, `box()`, `cond()`, `hstack()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`

