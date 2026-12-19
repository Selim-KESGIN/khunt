# dashboard.py
**Path:** `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py`
**Functions:** 4 | **Classes:** 1
**Chunks:** 14

---

## Imports

- `logging`
- `reflex`
- `reflex_ui.components.loading.loading_spinner`
- `reflex_ui.styles.CARD_STYLE`
- `reflex_ui.styles.COLORS`
- `reflex_ui.styles.STAT_CARD_STYLE`
- `reflex_ui.styles.STAT_LABEL_STYLE`
- `reflex_ui.styles.STAT_VALUE_STYLE`
- `requests`

## Functions

### `_timeseries_chart()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 204–252 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `dashboard_page()` |

**Signature:**
```python
def _timeseries_chart(data: list, color: str, title: str) -> rx.Component:
```

Zaman serisi cizgi grafigi.

Args:
    data: [{timestamp, value}, ...] listesi.
    color: Cizgi rengi.
    title: Grafik basligi.

Returns:
    rx.Component: Recharts LineChart.

**Calls:** `x_axis()`, `text()`, `box()`, `line_chart()`, `tooltip()`, `cartesian_grid()`, `y_axis()`, `vstack()`, `line()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `_bar_chart()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 255–305 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `dashboard_page()` |

**Signature:**
```python
def _bar_chart(data: list, x_key: str, y_key: str, title: str) -> rx.Component:
```

Cubuk grafigi.

Args:
    data: [{x_key, y_key}, ...] listesi.
    x_key: X ekseni alan adi.
    y_key: Y ekseni alan adi.
    title: Grafik basligi.

Returns:
    rx.Component: Recharts BarChart.

**Calls:** `x_axis()`, `text()`, `box()`, `tooltip()`, `cartesian_grid()`, `y_axis()`, `bar_chart()`, `bar()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `_pie_chart()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 308–347 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `dashboard_page()` |

**Signature:**
```python
def _pie_chart(data: list, title: str) -> rx.Component:
```

Pasta grafigi.

Args:
    data: [{name, value}, ...] listesi.
    title: Grafik basligi.

Returns:
    rx.Component: Recharts PieChart.

**Calls:** `pie_chart()`, `text()`, `box()`, `pie()`, `legend()`, `vstack()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `dashboard_page()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 354–612 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def dashboard_page() -> rx.Component:
```

Analytics dashboard sayfasi bileseni.

ECharts/Recharts grafikleri ile zenginlestirilmis
performans dashboard'u.

Returns:
    rx.Component: Dashboard VStack.

**Calls:** `text()`, `box()`, `spacer()`, `heading()`, `to_string()`, `select()`, `fragment()`, `switch()`, `_timeseries_chart()`, `button()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


## Class: `DashboardState`

Dashboard durum yonetimi.

Attributes:
    metrics: Pipeline metrikleri.
    timeseries: Zaman serisi verileri.
    search_trends: En cok aranan sorgular.
    doc_distribution: Dokuman dagilimi.
    cache_perf: Cache performansi.
    gpu_usage: GPU/CPU kullanimi.
    is_loading: Yuklenme durumu.
    error_message: Hata mesaji.
    auto_refresh: Otomatik yenileme acik/kapali.

**Methods:** 9

### `DashboardState.load_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 98–142 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `set_hours_range()` |

**Signature:**
```python
def load_all(self) -> None:
```

Tum dashboard verilerini API'den yukle.

**Calls:** `str()`, `get()`, `getLogger()`, `split()`, `json()`, `warning()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.toggle_auto_refresh()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 144–146 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def toggle_auto_refresh(self) -> None:
```

Otomatik yenilemeyi ac/kapat.

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.set_hours_range()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 148–154 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def set_hours_range(self, hours: str) -> None:
```

Zaman araligini degistir ve yeniden yukle.

**Calls:** `int()`, `load_all()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.doc_count_kanun()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 157–159 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_count_kanun(self) -> int:
```

Kanun sayisi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.doc_count_yonetmelik()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 162–164 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_count_yonetmelik(self) -> int:
```

Yonetmelik sayisi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.doc_categories()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 167–169 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_categories(self) -> list[dict]:
```

Kategori listesi.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.cache_hit_rate_display()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 172–177 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def cache_hit_rate_display(self) -> str:
```

Cache hit rate display formati.

**Calls:** `isinstance()`, `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.gpu_memory_display()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 180–187 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def gpu_memory_display(self) -> str:
```

GPU bellek kullanimi display formati.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`


### `DashboardState.ram_display()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reflex_ui/pages/dashboard.py` |
| **Line** | 190–197 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def ram_display(self) -> str:
```

RAM kullanimi display formati.

**Calls:** `get()`

**Imports:** `reflex`, `reflex_ui.components.loading.loading_spinner`, `reflex_ui.styles.CARD_STYLE`, `reflex_ui.styles.COLORS`, `reflex_ui.styles.STAT_CARD_STYLE`, `reflex_ui.styles.STAT_LABEL_STYLE`, `reflex_ui.styles.STAT_VALUE_STYLE`, `requests`

