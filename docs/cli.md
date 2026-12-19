# cli.py
**Path:** `/home/gm/_rag_system_pro/cli.py`
**Functions:** 8 | **Classes:** 0
**Chunks:** 8

---

## Imports

- `argparse`
- `collections.abc.Sequence`
- `config.get_config`
- `embedder_factory.EmbedderFactory`
- `health.SystemHealth`
- `hybrid_search.HybridSearchEngine`
- `json`
- `logging`
- `onnx_exporter.export_bge_onnx`
- `pathlib.Path`
- `pipeline_orchestrator.EmbeddingPipeline`
- `qdrant_manager.QdrantManager`
- `sys`

## Functions

### `setup_logging()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 37–51 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()`, `setup_middleware()` |

**Signature:**
```python
def setup_logging(verbose: bool = False) -> None:
```

Loglama seviyesini ayarla.

Args:
    verbose: True ise DEBUG seviyesi, yoksa INFO.

Side Effects:
    logging modulunun global seviyesini degistirir.

**Calls:** `basicConfig()`, `StreamHandler()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `handle_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 58–124 |
| **Type** | function |
| **Complexity** | 7  |

**Signature:**
```python
def handle_ingest(args: argparse.Namespace) -> int:
```

Ingestion subcommand handler.

Args:
    args: argparse namespace; doc_type, max_docs, resume, dry_run,
          use_onnx icerir.

Returns:
    int: Exit code (0: basarili, 1: hata).

Side Effects:
    EmbeddingPipeline olusturur ve calistirir.

**Calls:** `type()`, `getLogger()`, `run()`, `get_config()`, `error()`, `create()`, `check_dlq()`, `EmbeddingPipeline()`, `register_all_documents()`, `print()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `handle_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 127–213 |
| **Type** | function |
| **Complexity** | 6  |
| **Called by** | `handle_enter_key()`, `select_suggestion()` |

**Signature:**
```python
def handle_search(args: argparse.Namespace) -> int:
```

Search subcommand handler.

Args:
    args: argparse namespace; query, doc_types, top_k,
          use_onnx, onnx_path icerir.

Returns:
    int: Exit code (0: basarili, 1: hata).

Side Effects:
    HybridSearchEngine olusturur ve arama yapar.

**Calls:** `type()`, `close()`, `QdrantManager()`, `getLogger()`, `unload()`, `error()`, `create()`, `HybridSearchEngine()`, `connect()`, `len()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `handle_health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 216–244 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def handle_health(args: argparse.Namespace) -> int:
```

Health check subcommand handler.

Args:
    args: argparse namespace (bu subcommand icin ek parametre yok).

Returns:
    int: Exit code (0: ok, 1: critical, 2: warning).

Side Effects:
    SystemHealth.check_all() cagrilir.

**Calls:** `type()`, `error()`, `SystemHealth()`, `print()`, `dumps()`, `check_all()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `handle_export_onnx()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 247–307 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
def handle_export_onnx(args: argparse.Namespace) -> int:
```

Export ONNX subcommand handler.

BGE-M3 modelini HuggingFace'den indirip ONNX formatina cevirir.
Bu islem tek seferliktir; sonraki calistirmalarda export edilmis
model kullanilir.

Args:
    args: argparse namespace; output, max_seq_length icerir.

Returns:
    int: Exit code (0: basarili, 1: hata).

Side Effects:
    ONNX model dosyasi olusturur; ~2GB indirme yapabilir.

Example:
    python cli.py export-onnx
    python cli.py export-onnx --output ./models/bge-m3.onnx
    python cli.py export-o

**Calls:** `mkdir()`, `type()`, `getLogger()`, `error()`, `get_config()`, `print()`, `export_bge_onnx()`, `info()`, `Path()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `handle_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 310–339 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def handle_stats(args: argparse.Namespace) -> int:
```

Stats subcommand handler.

Args:
    args: argparse namespace (bu subcommand icin ek parametre yok).

Returns:
    int: Exit code (0: basarili, 1: hata).

Side Effects:
    Pipeline istatistiklerini gosterir.

**Calls:** `type()`, `getLogger()`, `error()`, `EmbeddingPipeline()`, `print()`, `dumps()`, `get_stats()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `build_parser()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 346–507 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()` |

**Signature:**
```python
def build_parser() -> argparse.ArgumentParser:
```

Ana argument parser'i olustur.

Returns:
    argparse.ArgumentParser: Tam yapilandirilmis parser.

**Calls:** `add_parser()`, `add_argument()`, `ArgumentParser()`, `add_subparsers()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/cli.py` |
| **Line** | 514–549 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def main(argv: Sequence[str] | None = None) -> int:
```

CLI giris noktasi.

Args:
    argv: Komut satiri argumanlari; None ise sys.argv kullanilir.

Returns:
    int: Exit code (0: basarili, 1: hata, 130: Ctrl+C).

Side Effects:
    Loglama yapilandirmasi, komut calistirma.

**Calls:** `setup_logging()`, `get()`, `handler()`, `build_parser()`, `parse_args()`, `print_help()`, `print()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `collections.abc.Sequence`, `config.get_config`, `embedder_factory.EmbedderFactory`, `pipeline_orchestrator.EmbeddingPipeline`

