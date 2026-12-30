# Intelligent Document Desk

[![CI](https://github.com/Shaon-12/-Intelligent-Document-desk/actions/workflows/ci.yml/badge.svg)](https://github.com/Shaon-12/-Intelligent-Document-desk/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.170-green)
![React](https://img.shields.io/badge/React-18-61dafb)

AI-powered document intelligence system: upload invoices, receipts, forms and
other business documents (PDF, images, spreadsheets, Word, archives), extract
structured fields to JSON with an LLM or a deterministic fallback, validate
them, flag duplicates and inconsistencies, and search by keyword or meaning.

- **Multi-format**: PDF, images (JPG/PNG/TIFF/WebP), spreadsheets (XLSX/XLS/CSV/ODS),
  Word (DOCX/DOC/ODT/RTF), PowerPoint (PPTX/PPT), JSON/XML, ZIP archives,
  Draw.io/VSDX — plus corrupt files, which fail gracefully with a retry action.
- **OCR**: Tesseract for scanned images and image-only PDFs, including Bangla.
- **AI extraction** (optional): any OpenAI-compatible endpoint — OpenAI,
  OpenRouter, Anthropic, Ollama (local), LM Studio, vLLM. With no LLM configured,
  a deterministic regex extractor runs instead, so the app always works offline.
- **Validation**: arithmetic checks (subtotal + tax vs total), missing fields,
  duplicate invoice numbers, and cross-verification against a reference spreadsheet.
- **Search**: keyword (`LIKE`) and semantic (cosine similarity over embeddings).
- **Frontend**: React + Tailwind single-page app served by FastAPI.

Architecture diagrams: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
Prompt design: [PROMPTS.md](PROMPTS.md).

## Screenshots

**Dashboard** — upload queue with per-document status, plus the counts that
matter at a glance:

![Dashboard](docs/screenshots/01-dashboard.png)

**Document view** — the source PDF beside the extracted fields, editable and
ready to approve:

![Document view with extracted details](docs/screenshots/02-document-detail.png)

## Quick start — Docker (recommended, any platform)

Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows/macOS)
or Docker Engine (Linux). No Python, Node or Tesseract install needed — the images
include everything.

```bash
git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git
cd -- -Intelligent-Document-desk
cp .env.example .env          # then edit DB_PASSWORD and API_KEY
docker compose up --build
```

Open **http://localhost:8000** (API docs at `/docs`).

Run the test suite inside the stack:

```bash
docker compose run --rm worker python -m pytest
```

## Quick start — local (no Docker)

Prerequisites: **Python 3.12+**, **Node 18+** (for the frontend build), and the
**Tesseract OCR binary** (only needed for scanned images):

| OS      | Command |
|---------|---------|
| Windows | `winget install UB-Mannheim.TesseractOCR` (or download the installer) |
| Linux   | `sudo apt install tesseract-ocr tesseract-ocr-ben` |
| macOS   | `brew install tesseract tesseract-lang` |

If Tesseract is not on `PATH`, set `TESSERACT_CMD` to its full path.
For Bangla OCR, install the `ben` language data (the Linux package above includes it).

```bash
git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git
cd -- -Intelligent-Document-desk
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

npm --prefix frontend ci && npm --prefix frontend run build   # builds the React UI into static/

export API_KEY=choose-a-secret # Windows: $env:API_KEY="choose-a-secret"
uvicorn app.main:app --reload
```

Open **http://localhost:8000**. Tests: `python -m pytest`.

Without `API_KEY` the server only answers requests from the same machine
(set `ALLOW_NO_AUTH=1` to override — not recommended).

## Configuration

Copy `.env.example` to `.env` (Docker reads it automatically; locally you can
export the same variables). **No API keys are baked into the repo** — you bring
your own.

| Variable | Default | Purpose |
|----------|---------|---------|
| `DB_PASSWORD` | — | PostgreSQL password (Docker) |
| `API_KEY` | — | Required for API/UI access; also sent as `X-API-Key` |
| `LLM_BASE_URL` | *(unset)* | OpenAI-compatible base URL. Unset = regex fallback mode |
| `LLM_API_KEY` | *(unset)* | Your LLM provider key (never committed) |
| `LLM_MODEL` | *(unset)* | Model id, e.g. `openai/gpt-4o-mini` |
| `OCR_LANG` | auto | Tesseract languages, e.g. `ben+eng` |
| `TESSERACT_CMD` | auto | Full path to the tesseract binary if not on PATH |
| `MAX_UPLOAD_MB` | 200 | Upload size limit |
| `EMBED` | on | Set `off` to disable the embedding model (tests) |

You can also paste the AI provider settings in the app itself (**gear icon →
Settings**). That key is stored in the database unencrypted, so restrict DB access.

Popular `LLM_BASE_URL` values:

```bash
# OpenRouter:  https://openrouter.ai/api/v1
# OpenAI:      https://api.openai.com/v1
# Anthropic:   https://api.anthropic.com/v1   (via OpenAI-compatible layer)
# Local/free:  http://localhost:11434/v1      (Ollama, no key)
```

## API overview

All endpoints except `/` require the `X-API-Key` header (or same-origin browser session).

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/documents` | Upload one or more files → background processing |
| GET | `/documents` | List / keyword search (`?search=`, `?document_type=`, `?category=`) |
| GET | `/documents/{id}` | Status + extracted JSON + validation errors |
| PUT | `/documents/{id}` | Correct a field (correction history is kept) |
| POST | `/documents/{id}/retry` | Re-run after a failure |
| POST | `/documents/{id}/reprocess` | Re-run extraction from scratch |
| GET | `/documents/{id}/file` | Original file |
| GET | `/semantic` | Semantic search (`?query=`) |
| GET | `/compare?a=&b=` | Cross-check two documents |
| GET | `/export` | Export results (CSV/JSON) |
| GET/PUT | `/settings` | AI provider settings |
| POST | `/settings/test`, `/settings/models` | Test connection / list models |
| GET | `/doctypes` | Document-type taxonomy |

Background flow: `upload → queued → worker (text/OCR → LLM or regex → validate → embed)`.

## Evaluation

A labeled dataset lives in `real/` (generate it with
`python generate_eval_dataset.py` — 25 files: PDF, scanned PNG, XLSX, CSV,
multi-page, missing field, math mismatch, duplicates, corrupt).

```bash
python evaluate.py real        # writes EVALUATION.md
```

Reports success rate, average processing time and per-field accuracy against
`real/labels.json`. Numbers compare with numeric tolerance, dates as actual
dates (formats vary per document), text case-insensitively.

Latest runs (2026-12-30, 25 files):

| Mode | Success | Field accuracy | Avg time |
|------|---------|----------------|----------|
| AI (`mimo-v2.6-flash:free`) | 96.0% (24/25) | **100.0%** (191/191) | 11.5s |
| Regex fallback (no LLM) | 96.0% (24/25) | **100.0%** (191/191) | 0.3s |

The only "failure" in both modes is the intentionally corrupt file.

## Tests

```bash
python -m pytest               # 34 tests: upload, OCR (incl. Bangla), validation,
                               # duplicates, search, cross-check, corrupt files, retry
```

## Troubleshooting

**`cd: -I: invalid option`** — the repository folder name starts with `-`, which
shells read as a flag. Use `cd -- -Intelligent-Document-desk` (or
`cd "./-Intelligent-Document-desk"`).

**`npm error code EUSAGE` / `npm ci` says there is no lockfile** — you are in the
repo root, but `package.json` lives in `frontend/`. Run
`npm --prefix frontend ci && npm --prefix frontend run build`.

**`docker compose up` fails: `required variable DB_PASSWORD is not set`** — copy
the example config first: `cp .env.example .env`.

**`docker: 'Docker Desktop' is not running`, or a WSL error** — Docker Desktop on
Windows needs the WSL2 backend. Run `wsl.exe --install --no-distribution` in an
**administrator** terminal, reboot, then start Docker Desktop. Verify with
`wsl --status` and `docker version`.

**Every upload fails with an authentication or model error** — `LLM_BASE_URL` is
set but `LLM_API_KEY`/`LLM_MODEL` are not. All three are required together.
Either fill in all three, or clear them to fall back to basic (regex) extraction.
See `.env.example`.

**`TesseractNotFoundError`, or OCR produces nothing** — install Tesseract (table
above). If it is not on `PATH`, set `TESSERACT_CMD` to the full path of the
binary.

**Port 8000 is already in use** — stop the other process, or run on another port:
`uvicorn app.main:app --port 8001`.

**The header says "Basic mode"** — that is expected until you connect a provider.
It is not an error: click **Connect AI** (or the gear icon), pick a provider,
paste your key and press **Test & save**. Without a key the app still works, using
the built-in regex extractor.

## Repository layout

```
app/            FastAPI app, extraction core, document-type taxonomy
frontend/       React + Vite + Tailwind source (builds into static/)
static/         Built UI assets served by FastAPI
tests/          pytest suite
docs/           Architecture diagrams, requirement status, test output, walkthrough script
real/           Evaluation dataset (git-ignored; regenerate locally)
evaluate.py     Evaluation harness        generate_eval_dataset.py  Dataset generator
```

## AI assistance disclosure

Developed with AI assistance (Claude, Anthropic): application code, tests and
documentation were generated and iterated with an AI coding assistant, and the
LLM extraction prompts are maintained by hand (see [PROMPTS.md](PROMPTS.md)).
The extraction/classification logic in `app/core.py` and the evaluation harness
were reviewed and verified locally — full test suite and evaluation run results
above.
