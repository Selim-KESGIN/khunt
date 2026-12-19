# preprocessing_pipeline.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/preprocessing_pipeline.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `logging`
- `preprocessing.deidentification.Deidentifier`
- `preprocessing.format_normalizer.FormatNormalizer`
- `preprocessing.legal_parser.LegalParser`
- `preprocessing.legal_term_normalizer.LegalTermNormalizer`
- `preprocessing.ocr_cleaner.OCRCleaner`
- `preprocessing.schema_validator.SchemaValidator`
- `typing.Any`

## Class: `PreprocessingPipeline`

Ana preprocessing pipeline orkestratoru.

**Methods:** 2

### `PreprocessingPipeline.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/preprocessing_pipeline.py` |
| **Line** | 20–26 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `SchemaValidator()`, `LegalTermNormalizer()`, `LegalParser()`, `Deidentifier()`, `FormatNormalizer()`, `OCRCleaner()`

**Imports:** `logging`, `typing.Any`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`, `preprocessing.schema_validator.SchemaValidator`


### `PreprocessingPipeline.process()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/preprocessing_pipeline.py` |
| **Line** | 28–91 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_full_pipeline_valid()`, `test_pipeline_quarantine_invalid()`, `test_pipeline_html_source()` |

**Signature:**
```python
def process(self, document: dict[str, Any]) -> dict[str, Any]:
```

Dokumani pipelinedan gecir.

**Calls:** `deidentify()`, `get()`, `ValueError()`, `detect_sections()`, `clean()`, `normalize()`, `len()`, `validate()`, `info()`, `warning()`

**Imports:** `logging`, `typing.Any`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`, `preprocessing.schema_validator.SchemaValidator`

