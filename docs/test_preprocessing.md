# test_preprocessing.py
**Path:** `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py`
**Functions:** 0 | **Classes:** 7
**Chunks:** 32

---

## Imports

- `os`
- `preprocessing.deidentification.Deidentifier`
- `preprocessing.format_normalizer.FormatNormalizer`
- `preprocessing.legal_parser.LegalParser`
- `preprocessing.legal_term_normalizer.LegalTermNormalizer`
- `preprocessing.ocr_cleaner.OCRCleaner`
- `preprocessing.preprocessing_pipeline.PreprocessingPipeline`
- `preprocessing.schema_validator.SchemaValidator`
- `pytest`
- `sys`

## Class: `TestDeidentifier`

**Methods:** 4

### `TestDeidentifier.test_mask_person()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 105–110 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_mask_person(self):
```

**Calls:** `len()`, `deidentify()`, `Deidentifier()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestDeidentifier.test_mask_tckn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 112–117 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_mask_tckn(self):
```

**Calls:** `deidentify()`, `Deidentifier()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestDeidentifier.test_mask_phone()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 119–124 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_mask_phone(self):
```

**Calls:** `deidentify()`, `Deidentifier()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestDeidentifier.test_returns_mapping()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 126–131 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_returns_mapping(self):
```

**Calls:** `deidentify()`, `Deidentifier()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestFormatNormalizer`

**Methods:** 4

### `TestFormatNormalizer.test_plain_normalize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 56–62 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_plain_normalize(self):
```

**Calls:** `isinstance()`, `FormatNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestFormatNormalizer.test_html_strip()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 64–70 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_html_strip(self):
```

**Calls:** `FormatNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestFormatNormalizer.test_markdown_heading()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 72–76 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_markdown_heading(self):
```

**Calls:** `FormatNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestFormatNormalizer.test_invalid_format_raises()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 78–81 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_invalid_format_raises(self):
```

**Calls:** `raises()`, `FormatNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestLegalParser`

**Methods:** 3

### `TestLegalParser.test_detect_sections_basic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 135–142 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_detect_sections_basic(self):
```

**Calls:** `LegalParser()`, `detect_sections()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestLegalParser.test_detect_sections_no_anchors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 144–149 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_detect_sections_no_anchors(self):
```

**Calls:** `len()`, `LegalParser()`, `detect_sections()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestLegalParser.test_get_section_types()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 151–156 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_section_types(self):
```

**Calls:** `LegalParser()`, `get_section_types()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestLegalTermNormalizer`

**Methods:** 3

### `TestLegalTermNormalizer.test_expand_madde_reference()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 85–89 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_expand_madde_reference(self):
```

**Calls:** `LegalTermNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestLegalTermNormalizer.test_expand_synonym()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 91–95 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_expand_synonym(self):
```

**Calls:** `LegalTermNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestLegalTermNormalizer.test_no_change_for_unknown()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 97–101 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_no_change_for_unknown(self):
```

**Calls:** `LegalTermNormalizer()`, `normalize()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestOCRCleaner`

**Methods:** 5

### `TestOCRCleaner.test_fix_garbled_chars()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 23–27 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_fix_garbled_chars(self):
```

**Calls:** `OCRCleaner()`, `fix_garbled_chars()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestOCRCleaner.test_normalize_whitespace()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 29–33 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_normalize_whitespace(self):
```

**Calls:** `normalize_whitespace()`, `OCRCleaner()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestOCRCleaner.test_fix_hyphenation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 35–39 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_fix_hyphenation(self):
```

**Calls:** `fix_hyphenation()`, `OCRCleaner()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestOCRCleaner.test_clean_full_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 41–47 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_clean_full_pipeline(self):
```

**Calls:** `count()`, `clean()`, `OCRCleaner()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestOCRCleaner.test_clean_raises_on_none()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 49–52 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_clean_raises_on_none(self):
```

**Calls:** `raises()`, `clean()`, `OCRCleaner()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestPreprocessingPipeline`

**Methods:** 3

### `TestPreprocessingPipeline.test_full_pipeline_valid()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 183–197 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_full_pipeline_valid(self):
```

**Calls:** `process()`, `PreprocessingPipeline()`, `len()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestPreprocessingPipeline.test_pipeline_quarantine_invalid()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 199–210 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pipeline_quarantine_invalid(self):
```

**Calls:** `process()`, `PreprocessingPipeline()`, `len()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestPreprocessingPipeline.test_pipeline_html_source()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 212–224 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pipeline_html_source(self):
```

**Calls:** `process()`, `PreprocessingPipeline()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


## Class: `TestSchemaValidator`

**Methods:** 3

### `TestSchemaValidator.test_valid_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 160–165 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_valid_document(self):
```

**Calls:** `validate()`, `SchemaValidator()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestSchemaValidator.test_missing_field()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 167–173 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_missing_field(self):
```

**Calls:** `any()`, `validate()`, `SchemaValidator()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`


### `TestSchemaValidator.test_too_short()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/preprocessing/test_preprocessing.py` |
| **Line** | 175–179 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_too_short(self):
```

**Calls:** `validate()`, `SchemaValidator()`

**Imports:** `os`, `sys`, `pytest`, `preprocessing.deidentification.Deidentifier`, `preprocessing.format_normalizer.FormatNormalizer`, `preprocessing.legal_parser.LegalParser`, `preprocessing.legal_term_normalizer.LegalTermNormalizer`, `preprocessing.ocr_cleaner.OCRCleaner`

