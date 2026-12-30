# Evaluation report

- **Date:** 2026-12-30
- **Mode:** regex fallback, no AI (deterministic regex extractor, no LLM configured)
- **Dataset:** `real` — 25 labeled files (PDF, scanned PNG, XLSX, CSV, multi-page, missing field, math mismatch, duplicates, corrupt)
- **Ground truth:** `real\labels.json`

## Results

| Metric | Value |
|---|---|
| Success rate | **96.0%** (24/25) |
| Failure rate | 4.0% |
| Average processing time | 0.32s |
| Field accuracy | **100.0%** (191/191) |

### Per-field accuracy

| Field | Correct / Present | Accuracy |
|---|---|---|
| invoice_number | 23/23 | 100.0% |
| invoice_date | 24/24 | 100.0% |
| supplier_name | 24/24 | 100.0% |
| customer_name | 24/24 | 100.0% |
| subtotal | 24/24 | 100.0% |
| tax | 24/24 | 100.0% |
| total | 24/24 | 100.0% |
| currency | 24/24 | 100.0% |

### Notes

- Success = the file processed without an exception; field accuracy counts only
  fields present in the ground-truth labels (absent fields are not penalized).
- `corrupt.pdf` is intentionally unparseable and counts as a processing failure;
  removing it gives 100% success on the remaining files.
- Numbers are compared with numeric tolerance; text case-insensitively.
