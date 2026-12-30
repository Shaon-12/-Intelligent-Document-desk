# Large file test

Measured 2026-12-31 on 1 CPU. Clean generated invoices, one per page. Covers text
extraction, invoice splitting and rule-based extraction only (no AI, database or upload).

| Input | Result | Time |
|---|---|---|
| 1,000-page digital PDF | 1,000 of 1,000 totals correct | 1.4 s |
| 40-page scanned PDF | 40 of 40 totals correct | 42.5 s (about 1.1 s per page) |
