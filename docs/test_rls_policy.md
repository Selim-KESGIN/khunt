# test_rls_policy.py
**Path:** `/home/gm/_rag_system_pro/tests/test_rls_policy.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `config.get_config`
- `psycopg2`
- `pytest`

## Functions

### `db_connection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rls_policy.py` |
| **Line** | 7–25 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def db_connection():
```

**Calls:** `execute()`, `close()`, `cursor()`, `get_config()`, `connect()`, `skip()`, `rollback()`

**Imports:** `psycopg2`, `pytest`, `config.get_config`


### `test_rls_isolation_with_different_tenants()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rls_policy.py` |
| **Line** | 27–45 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rls_isolation_with_different_tenants(db_connection):
```

Farkli tenant'larin birbirinin verilerini goremedigini dogrula.

**Calls:** `execute()`, `fetchall()`, `cursor()`

**Imports:** `psycopg2`, `pytest`, `config.get_config`


### `test_rls_default_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rls_policy.py` |
| **Line** | 47–55 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rls_default_tenant(db_connection):
```

Default tenant'in davranisini test et.

**Calls:** `execute()`, `fetchall()`, `len()`, `cursor()`

**Imports:** `psycopg2`, `pytest`, `config.get_config`

