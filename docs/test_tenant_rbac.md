# test_tenant_rbac.py
**Path:** `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py`
**Functions:** 7 | **Classes:** 0
**Chunks:** 7

---

## Imports

- `api.security.rbac.User`
- `api.security.rbac.require_tenant`
- `fastapi.Depends`
- `fastapi.FastAPI`
- `fastapi.testclient.TestClient`

## Functions

### `kanun_data()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 8–9 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def kanun_data(user: User = Depends(require_tenant("kanun"))):
```

**Calls:** `Depends()`, `get()`, `require_tenant()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `any_data()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 12–13 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def any_data(user: User = Depends(require_tenant(None))):
```

**Calls:** `Depends()`, `get()`, `require_tenant()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `test_tenant_rbac_success()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 17–22 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_rbac_success():
```

Test that correct tenant can access the route.

**Calls:** `get()`, `json()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `test_tenant_rbac_forbidden()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 24–29 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_rbac_forbidden():
```

Test that incorrect tenant gets 403 Forbidden.

**Calls:** `get()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `test_tenant_rbac_admin_bypass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 31–36 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_rbac_admin_bypass():
```

Test that admin can access regardless of tenant.

**Calls:** `get()`, `json()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `test_tenant_rbac_any_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 38–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_rbac_any_tenant():
```

Test that required_tenant=None allows any tenant.

**Calls:** `get()`, `json()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`


### `test_tenant_rbac_no_auth_header()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tenant_rbac.py` |
| **Line** | 44–51 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_tenant_rbac_no_auth_header():
```

Test fallback to anonymous user when no header is provided.

**Calls:** `get()`, `json()`

**Imports:** `api.security.rbac.User`, `api.security.rbac.require_tenant`, `fastapi.Depends`, `fastapi.FastAPI`, `fastapi.testclient.TestClient`

