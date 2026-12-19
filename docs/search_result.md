# search_result.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/components/search_result.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `reflex`
- `reflex_ui.styles.COLORS`

## Functions

### `_doc_type_badge()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/search_result.py` |
| **Line** | 18–48 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `search_result_card()` |

**Signature:**
```python
def _doc_type_badge(doc_type: rx.Var[str]) -> rx.Component:
```

Dokuman tipi rozeti (renkli).

Args:
    doc_type: Arama sonucundaki doc_type degeri (Var).

Returns:
    rx.Component: Renkli badge bileseni.

**Calls:** `cond()`, `badge()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`


### `_score_pill()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/search_result.py` |
| **Line** | 51–69 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `search_result_card()` |

**Signature:**
```python
def _score_pill(label: str, value: float, color: str) -> rx.Component:
```

Skor gostergesi.

Args:
    label: Skor etiketi (ornegin "RRF").
    value: Skor degeri (0-1 arasi).
    color: Pill arka plan rengi.

Returns:
    rx.Component: Kucuk skor pill bileseni.

**Calls:** `hstack()`, `text()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`


### `search_result_card()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/components/search_result.py` |
| **Line** | 72–229 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def search_result_card(result: dict) -> rx.Component:
```

Arama sonucu karti bileseni.

    Her sonuc icin genisletilebilir kart. Dokuman tipi rozeti,
baslik, hiyerarsik yol, skorlar (final, RRF, rerank) ve
metin icerigi gosterir.

    Args:
        result: SearchResultUI.to_dict() ciktisi.
            Beklenen alanlar: doc_type, title, section_path,
            text, final_score, rrf_score, rerank_score, bm25_score,
            vector_score.

    Returns:
        rx.Component: Sonuc karti VStack bileseni.

    Layout:
        +------------------------

**Calls:** `fragment()`, `text()`, `get()`, `to()`, `_score_pill()`, `box()`, `length()`, `cond()`, `_doc_type_badge()`, `badge()`

**Imports:** `reflex`, `reflex_ui.styles.COLORS`

