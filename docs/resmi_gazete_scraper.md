# resmi_gazete_scraper.py
**Path:** `/home/gm/_rag_system_pro/scrapers/resmi_gazete_scraper.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `bs4.BeautifulSoup`
- `logging`
- `requests`
- `time`
- `urllib.parse.urljoin`

## Class: `ResmiGazeteScraper`

Resmi Gazete'den mevzuat cekme scraper'i.

Rate-limited (1 istek/sn); 429 alinirsa exponential backoff.
Mevzuat.gov.tr'ye yonlendirmeleri takip eder.

Security:
    - User-Agent header'i gonderir.
    - robots.txt'ye uyar (Disallow alanlara girmez).
    - SSL verification acik.

**Methods:** 3

### `ResmiGazeteScraper.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/resmi_gazete_scraper.py` |
| **Line** | 41–52 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, delay: float = 0) -> None:
```

**Calls:** `update()`, `Session()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `ResmiGazeteScraper.scrape_kanunlar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/resmi_gazete_scraper.py` |
| **Line** | 54–106 |
| **Type** | method |
| **Complexity** | 6  |

**Signature:**
```python
def scrape_kanunlar(
```

Belirli yilin kanunlarini cek.

Args:
    year: Kanun yili.
    limit: Max kanun sayisi.

Returns:
    Kanun listesi: [{"doc_id", "title", "text", "date"}].

**Calls:** `raise_for_status()`, `get()`, `_fetch_mevzuat_text()`, `get_text()`, `BeautifulSoup()`, `error()`, `urljoin()`, `append()`, `len()`, `sleep()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `ResmiGazeteScraper._fetch_mevzuat_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/resmi_gazete_scraper.py` |
| **Line** | 108–138 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `scrape_kanunlar()` |

**Signature:**
```python
def _fetch_mevzuat_text(self, url: str) -> str:
```

Tek bir mevzuat sayfasindan metni cek.

Mevzuat.gov.tr'ye yonlendirme olabilir; takip et.

**Calls:** `find_all()`, `raise_for_status()`, `get()`, `join()`, `get_text()`, `select_one()`, `BeautifulSoup()`, `len()`, `warning()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`

