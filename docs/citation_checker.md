# citation_checker.py
**Path:** `/home/gm/_rag_system_pro/evaluation/citation_checker.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `logging`
- `re`
- `typing.Any`

## Class: `CitationChecker`

LLM ciktisindaki kaynak atiflarini (ornegin: [Kaynak: ...]) ayiklar ve dogrular.

**Methods:** 2

### `CitationChecker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/citation_checker.py` |
| **Line** | 22–24 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, citation_pattern: Optional[re.Pattern] = None) -> None:
```

CitationChecker sinifini baslatir ve atif desenini ayarlar.

**Imports:** `logging`, `re`, `typing.Any`


### `CitationChecker.check_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/citation_checker.py` |
| **Line** | 26–96 |
| **Type** | method |
| **Complexity** | 18 ⚠️ |

**Signature:**
```python
def check_citations(self, llm_response: str, sources: list[Any]) -> tuple[bool, str]:
```

LLM cevabindaki atiflari RAG kaynaklariyla karsilastir.

Args:
    llm_response: LLM'in urettigi raw metin.
    sources: RAG pipeline'indan donen (RAGSource veya dict) gecerli kaynaklar.
    
Returns:
    is_valid (bool): Metinde halusinasyon yoksa (veya hic atif yoksa) True.
    safe_response (str): Guvenli (atiflari temizlenmis) yanit veya fallback mesaji.

**Calls:** `str()`, `hasattr()`, `add()`, `get()`, `getattr()`, `replace()`, `isdigit()`, `len()`, `isinstance()`, `lower()`

**Imports:** `logging`, `re`, `typing.Any`

