# Intelligent Document Desk

Upload invoices, receipts and other business documents, extract their data,
check it for errors, correct it and search it.

- **Files:** PDF, JPG, PNG, TIFF, WebP, XLSX, XLS, CSV, Word, PowerPoint and more
- **OCR:** Tesseract, English and Bangla
- **Extraction:** any OpenAI-compatible AI provider, or built-in rules without a key
- **Checks:** totals, missing fields, duplicates, PDF-to-PDF and PDF-to-spreadsheet
- **Search:** keyword and meaning-based

## Screenshots

**Dashboard** — the upload queue with live status, and the counts that matter
at a glance.

![Dashboard showing 13 documents: 12 completed, 1 needs review, 0 failed](docs/screenshots/01-dashboard.png)

**Document view** — the original file beside the extracted fields, editable and
ready to approve.

![Document view: source PDF next to the extracted invoice fields and line items](docs/screenshots/02-document-detail.png)

## Demo video

Watch the application walkthrough:

<video src="https://raw.githubusercontent.com/Shaon-12/-Intelligent-Document-desk/main/docs/videos/document-desk-features.mp4" width="600" controls></video>

## Quick start with Docker

Needs [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows, macOS)
or Docker Engine with Compose (Linux).

```bash
git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git desk
cd desk
cp .env.example .env      # set DB_PASSWORD and API_KEY
docker compose up --build
```

Open <http://localhost:8000>. For setup, including running without Docker, see
the **[Installation guide](docs/INSTALL_GUIDE.md)**. To learn the app, see the
**[User guide](docs/USER_GUIDE.md)**.

## Documentation

| Document | Contents |
|---|---|
| [Installation guide](docs/INSTALL_GUIDE.md) | Setup, AI connection, updates, troubleshooting |
| [User guide](docs/USER_GUIDE.md) | How to use the app, screen by screen |
| [Architecture](docs/ARCHITECTURE.md) | System diagram and database schema |
| [Evaluation](docs/EVALUATION.md) | Measured accuracy and timing |
| [Large file test](docs/LOAD_TEST.md) | Timing for large PDFs |
| [Test results](docs/TEST_RESULTS.txt) | Saved test run |
| [Prompts](docs/PROMPTS.md) | AI prompt design |

## Project layout

```
app/        FastAPI backend and extraction logic
frontend/   React source (builds into static/)
static/     Built web interface
tests/      Automated tests
scripts/    Evaluation and dataset tools
docs/       Documentation and screenshots
```

## Known limitations

- Evaluation uses a small labeled dataset and does not measure line items.
- Large files were tested only partly; see [docs/LOAD_TEST.md](docs/LOAD_TEST.md).
- One shared access key; there are no user accounts.
- The AI provider key is stored unencrypted in the database.
- No built-in HTTPS, so do not expose the app publicly as it is.

## AI assistance disclosure

Developed with AI assistance (Claude, Anthropic): application code, tests and
documentation were generated and iterated with an AI coding assistant, and the
LLM extraction prompts are maintained by hand (see [docs/PROMPTS.md](docs/PROMPTS.md)).
The extraction/classification logic in `app/core.py` and the evaluation harness
were reviewed and verified locally.
