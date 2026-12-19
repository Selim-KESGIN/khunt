# neo4j_graph_builder.py
**Path:** `/home/gm/_rag_system_pro/neo4j_graph_builder.py`
**Functions:** 8 | **Classes:** 0
**Chunks:** 8

---

## Imports

- `logging`
- `neo4j.GraphDatabase`
- `psycopg2`
- `psycopg2.extras.DictCursor`
- `re`
- `sys`
- `tqdm.tqdm`

## Functions

### `create_constraints_and_indexes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 32–45 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `main()` |

**Signature:**
```python
def create_constraints_and_indexes(driver):
```

Faz 1: İndekslerin ve kısıtların oluşturulması

**Calls:** `run()`, `info()`, `session()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `parse_and_import_maddeler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 47–109 |
| **Type** | function |
| **Complexity** | 7  |
| **Called by** | `main()` |

**Signature:**
```python
def parse_and_import_maddeler(pg_conn, driver):
```

Faz 2: Kanun metinlerinden maddeleri regex ile ayıklama ve import

**Calls:** `group()`, `list()`, `search()`, `append()`, `fetchone()`, `str()`, `run()`, `len()`, `fetchall()`, `cursor()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `_write_madde_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 111–121 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `parse_and_import_maddeler()` |

**Signature:**
```python
def _write_madde_batch(driver, batch):
```

**Calls:** `run()`, `session()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `import_yonetmelikler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 123–139 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()` |

**Signature:**
```python
def import_yonetmelikler(pg_conn, driver):
```

Faz 3: Yönetmeliklerin import edilmesi

**Calls:** `execute()`, `fetchall()`, `cursor()`, `run()`, `session()`, `info()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `import_kararlar_and_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 141–231 |
| **Type** | function |
| **Complexity** | 13 ⚠️ |
| **Called by** | `main()` |

**Signature:**
```python
def import_kararlar_and_citations(pg_conn, driver, kanun_numara_map):
```

Faz 4 & Faz 5: Kararların akış halinde okunması, atıfların parse edilmesi ve yükleme

**Calls:** `execute()`, `fetchone()`, `close()`, `group()`, `finditer()`, `get()`, `cursor()`, `update()`, `str()`, `tqdm()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `_execute_graph_transaction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 233–259 |
| **Type** | function |
| **Complexity** | 4  |
| **Called by** | `import_kararlar_and_citations()` |

**Signature:**
```python
def _execute_graph_transaction(driver, karar_batch, daire_batch, atif_batch):
```

Toplu UNWIND Cypher sorgularının çalıştırılması

**Calls:** `run()`, `session()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `verify_import()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 261–276 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `main()` |

**Signature:**
```python
def verify_import(driver):
```

Faz 6: Çıktı ve Bütünlük Kontrolü

**Calls:** `run()`, `info()`, `session()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/neo4j_graph_builder.py` |
| **Line** | 278–306 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def main():
```

**Calls:** `import_yonetmelikler()`, `exit()`, `close()`, `driver()`, `parse_and_import_maddeler()`, `import_kararlar_and_citations()`, `error()`, `verify_import()`, `critical()`, `connect()`

**Imports:** `logging`, `re`, `sys`, `psycopg2`, `neo4j.GraphDatabase`, `psycopg2.extras.DictCursor`, `tqdm.tqdm`

