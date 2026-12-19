# benchmark_hnsw.py
**Path:** `/home/gm/_rag_system_pro/scripts/benchmark_hnsw.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `argparse`
- `logging`
- `random`

## Functions

### `run_benchmark()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/benchmark_hnsw.py` |
| **Line** | 8–48 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
def run_benchmark(m_values, ef_construct_values, ef_search_values, points=1000):
```

Mock HNSW Benchmark.
Gercek senaryoda QdrantManager ile farkli HNSW ayarlariyla
koleksiyonlar olusturulup ayni query seti test edilir.

**Calls:** `basicConfig()`, `min()`, `getLogger()`, `uniform()`, `append()`, `print()`, `info()`, `sort()`

**Imports:** `argparse`, `logging`, `random`

