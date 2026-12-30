# User guide

## 1. Run with Docker (easiest)

1. Install Docker Desktop (Windows, macOS) and start it, or Docker Engine with Compose (Linux).
2. Download the project:
   ```bash
   git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git desk
   cd desk
   ```
3. Create the settings file: `cp .env.example .env`
4. Open `.env` and set `DB_PASSWORD` (letters and digits) and `API_KEY` (your own secret).
5. Start: `docker compose up --build`
6. Open <http://localhost:8000>. In **Settings**, enter your `API_KEY` as the **App access key**.

Stop with `docker compose down`. Your data is kept. `docker compose down -v` **deletes it**.

## 2. Run without Docker

Needs Python 3.12+. For scans and images also install Tesseract:

| System | Command |
|---|---|
| Windows | `winget install UB-Mannheim.TesseractOCR` (select Bengali for Bangla) |
| Linux | `sudo apt install tesseract-ocr tesseract-ocr-ben` |
| macOS | `brew install tesseract tesseract-lang` |

Linux or macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app
```

Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app
```

Node.js 18+ is only needed if you change the interface:
`npm --prefix frontend ci` then `npm --prefix frontend run build`.

## 3. Connect AI (optional)

Without AI, built-in rules extract the data (no line items).

1. Click **Connect AI** or the settings icon.
2. Choose a provider, or enter the API address.
3. Enter your API key and model.
4. Test and save.

For Ollama on your own PC use `http://localhost:11434/v1`. With Docker Desktop use
`http://host.docker.internal:11434/v1`.

## 4. Use the app

1. **Upload:** drag files into the window. Each one shows its processing status.
2. **Review:** open a document to see the original beside the extracted details.
3. **Correct:** edit any wrong value, then **Save draft**. Checks run again.
4. **Retry:** use **Retry processing** for a failed file, or **Reprocess** to extract again.
5. **Search:** type in **Search documents**. Turn on **Search by meaning** for related results.
6. **Export:** download the results as JSON, CSV or Excel.

## 5. Settings in `.env`

| Name | Purpose |
|---|---|
| `DB_PASSWORD` | Database password (Docker) |
| `API_KEY` | App access key |
| `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` | AI provider (settings saved in the app override these) |
| `MAX_UPLOAD_MB` | Upload size limit, default 200 |
| `MAX_UNZIPPED_MB` | Largest unzipped size of a Word, Excel or ZIP file, default 500 |

Without `API_KEY` (local run), only the same computer can use the app.

## 6. Problems

| Problem | Fix |
|---|---|
| `DB_PASSWORD` or `API_KEY` "set it" error | Create `.env` and fill in both |
| Docker reports a WSL error on Windows | Run `wsl --install --no-distribution` as administrator, then restart |
| OCR fails | Install Tesseract, or set `TESSERACT_CMD` to its full path |
| AI uploads fail | Check the address, key and model in Settings |
| Port 8000 is busy | Without Docker: `uvicorn app.main:app --port 8001` |

## 7. For developers

```bash
python -m pytest
python -m scripts.generate_eval_dataset          # creates real/
python -m scripts.evaluate real                  # writes docs/EVALUATION.md
```

API reference: <http://localhost:8000/docs>. Send the header `X-API-Key` if a key is set.
