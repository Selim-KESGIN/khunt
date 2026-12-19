# test_faz4.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz4.py`
**Functions:** 0 | **Classes:** 5
**Chunks:** 36

---

## Imports

- `ast`
- `glob`
- `os`
- `unittest`

## Class: `TestFaz4API`

4.3-4.4: Streaming + Atif API endpoint'leri.

**Methods:** 7

### `TestFaz4API.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 123–132 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `read()`, `join()`, `open()`, `glob()`, `parse()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_rag_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 134–136 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_endpoint(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_rag_chat_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 138–140 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_chat_endpoint(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_rag_stream_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 142–144 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_stream_endpoint(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_rag_response_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 146–152 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_response_model(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_streaming_response_import()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 154–156 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_streaming_response_import(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4API.test_sse_format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 158–160 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_sse_format(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


## Class: `TestFaz4ConversationMemory`

4.6: Chat gecmisi.

**Methods:** 5

### `TestFaz4ConversationMemory.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 195–198 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`, `join()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4ConversationMemory.test_conversation_memory_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 200–205 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_conversation_memory_class(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4ConversationMemory.test_add_turn_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 207–212 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_add_turn_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4ConversationMemory.test_format_context_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 214–219 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_format_context_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4ConversationMemory.test_turn_dataclass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 221–225 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_turn_dataclass(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


## Class: `TestFaz4LLMService`

4.1: LLM servis modulu.

**Methods:** 9

### `TestFaz4LLMService.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 23–26 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`, `join()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_llm_service_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 28–33 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_llm_service_class(self):
```

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_ollama_provider()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 35–39 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_ollama_provider(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_openai_provider()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 41–45 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_openai_provider(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_anthropic_provider()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 47–51 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_anthropic_provider(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_legal_expert_system_prompt()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 53–55 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_legal_expert_system_prompt(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_prompt_templates()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 57–62 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_prompt_templates(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_streaming_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 64–69 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_streaming_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4LLMService.test_generate_rag_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 71–76 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_generate_rag_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


## Class: `TestFaz4QueryExpansion`

4.5: Sorgu genişletme.

**Methods:** 4

### `TestFaz4QueryExpansion.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 167–170 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`, `join()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4QueryExpansion.test_query_expansion_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 172–177 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_query_expansion_class(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4QueryExpansion.test_legal_synonyms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 179–181 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_legal_synonyms(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4QueryExpansion.test_hyde_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 183–188 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_hyde_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`, `startswith()`

**Imports:** `ast`, `os`, `unittest`, `glob`


## Class: `TestFaz4RAGChain`

4.2: RAG chain.

**Methods:** 6

### `TestFaz4RAGChain.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 83–86 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`, `join()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4RAGChain.test_rag_chain_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 88–92 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_rag_chain_class(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4RAGChain.test_run_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 94–98 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_run_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4RAGChain.test_run_stream_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 100–105 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_run_stream_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4RAGChain.test_run_multi_turn_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 107–112 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_run_multi_turn_method(self):
```

**Calls:** `isinstance()`, `walk()`, `fail()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestFaz4RAGChain.test_max_context_tokens()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz4.py` |
| **Line** | 114–116 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_max_context_tokens(self):
```

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`

