# Walkthrough video script (5–7 min)

Server is already running: http://localhost:8000 (local uvicorn, AI = TokenHarbor/MiMo).
If asked for an API key in the UI, enter: `dev-smoke-key`

## Scene 1 — Intro (20s)
- Show repo URL, say: "Intelligent Document Desk — AI-powered document intelligence
  for Care Guide task 1.3. React + FastAPI + background worker + PostgreSQL/Redis in
  Docker, or standalone locally."

## Scene 2 — Upload pipeline (90s)
1. Drag `real/invoice_01.pdf` into the upload area → status goes queued → processing → completed.
2. Open the document → show extracted JSON (invoice_number, dates, totals…).
3. Drag `real/scan_01.png` (scanned/rotated/blurry image) → completed → OCR extracted fields.
4. Drag `real/sheet_01.xlsx` and `real/export_01.csv` → completed.
5. Drag `real/corrupt.pdf` → status **failed** with a readable error → click **Retry** (stays failed, as expected — graceful handling).

## Scene 3 — Validation & correction (60s)
- Open `real/math_mismatch.xlsx` doc → highlight validation error
  "Subtotal + tax does not equal total".
- Edit the wrong total field in the UI → save → error clears, correction appears in history.

## Scene 4 — Search (60s)
- Keyword search: type `invoice` (or a supplier name) → results filter instantly.
- Semantic search: type a *concept* like "toner cartridge purchase" → relevant docs by meaning
  (embedding model, cosine similarity).

## Scene 5 — Cross-check & settings (60s)
- Cross-check: compare two documents (`/compare`) → match/mismatch report.
- Gear icon → Settings: provider = TokenHarbor, model = `mimo-v2.6-flash:free`,
  click **Test & save** → green "ok" (shows bring-your-own-key, no hardcoded secrets).

## Scene 6 — Evidence (40s)
- Terminal: `python -m pytest` → 34 passed.
- Open `EVALUATION.md` → 96% success, 100% field accuracy (AI mode).
- Mention `docs/ARCHITECTURE.md` diagrams and AI disclosure in README.

## Tips
- Record 1920×1080, keep mouse movements slow.
- Pre-warm: upload the 4 good files once before recording so statuses complete fast
  (AI extraction takes ~10s/file).
- Corrupt file demo: use a fresh upload so viewers see the failure live.
