# Installation and Setup Guide

Follow this guide from top to bottom. At the end, Intelligent Document Desk will be running on your computer. To learn how to use it, read the [User Guide](USER_GUIDE.md).

| Your computer | Follow these parts |
|---|---|
| Windows | Part 1, then Parts 3 and 4 |
| Linux | Part 2, then Parts 3 and 4 |

AI is optional ([Part 5](#part-5-connect-ai-optional)).

## Part 1: Install on Windows

**You need:** a 64-bit Windows 10 or 11 computer that meets Docker Desktop's requirements, an internet connection, and ideally 8 GB of memory and 10 GB of free disk space.

**How to open PowerShell:** press the **Windows** key, type `powershell`, and press **Enter**. Paste one command line at a time (right-click to paste), press **Enter**, and wait for it to finish.

### Step 1: Install Docker Desktop

Docker Desktop runs the app. Use **one** of these ways.

**By command:** open PowerShell and run:

```powershell
winget install -e --id Docker.DockerDesktop
```

**Manually** (also use this if `winget` is not recognised):

1. Open <https://www.docker.com/products/docker-desktop/>.
2. Choose **Download Docker Desktop**, then **Windows (AMD64)**, which suits most PCs. Choose **ARM64** only if your PC has an ARM processor (see **Settings > System > About > System type**).
3. Open the installer from your **Downloads** folder.
4. Keep **Use WSL 2** selected if asked, and finish.

Docker requires a paid licence for larger organisations.

### Step 2: Turn on WSL and restart

WSL is a Windows feature that Docker needs. Right-click **PowerShell** in the Start menu, choose **Run as administrator**, and run:

```powershell
wsl --install --no-distribution
```

**Restart your computer.** Then open **Docker Desktop**, accept the terms (you can skip signing in), and wait for **Engine running**.

### Step 3: Download the app

Choose **Option A or Option B**, not both. Both put the app in `Downloads\DocumentDesk`.

#### Option A: Download the ZIP (no Git needed)

1. Open <https://github.com/Shaon-12/-Intelligent-Document-desk>.
2. Click the green **Code** button, then **Download ZIP**.
3. Open your **Downloads** folder. Right-click the ZIP file and choose **Extract All**.
4. In the box that appears, the folder address ends with the ZIP's name. **Delete that last part** so the address ends with `\Downloads`, then click **Extract**.
5. In **Downloads**, right-click the new folder `-Intelligent-Document-desk-main`, choose **Rename**, and type `DocumentDesk`.
6. Open `DocumentDesk`. You should see `docker-compose.yml` inside. If you see only another folder, move that folder's contents up into `DocumentDesk`.

#### Option B: Download by command (uses Git)

Install Git, then close PowerShell:

```powershell
winget install -e --id Git.Git
```

If that does not work, install Git from <https://git-scm.com/downloads>.

Open a **new, normal** PowerShell window and run:

```powershell
cd $HOME\Downloads
git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git DocumentDesk
```

### Step 4: Set your two passwords

**This step is for both options.** Open a normal PowerShell window and run:

```powershell
cd $HOME\Downloads\DocumentDesk
if (!(Test-Path .env)) { Set-Content .env "DB_PASSWORD=ChangeThisDb123", "API_KEY=ChangeThisApp456" }
notepad .env
```

If the first line shows an error, go back to Step 3 and check the folder name.

Notepad opens. `ChangeThisDb123` and `ChangeThisApp456` are only **examples**. Replace them with your own passwords: change the text **after** each `=` sign, using letters and numbers with no spaces. Press **Ctrl + S** and close Notepad. To change them later, see [Change your passwords](#change-your-passwords).

| Line | What it is | Will you type it again? |
|---|---|---|
| `DB_PASSWORD` | Protects the stored data. **Do not change it after the first start.** | No |
| `API_KEY` | Your **App access key**, a password you make up | Yes, in the app. Write it down. |

Neither of these is an AI key. You do not get them from any website.

**Now go to [Part 3](#part-3-start-the-app).**

## Part 2: Install on Linux

Open the **Terminal** app and run the commands for your distribution. When asked for a password, type your Linux login password (nothing appears as you type).

### Linux step A: Install Docker and Git

**Ubuntu or Debian**

```bash
sudo apt update
sudo apt install -y curl git nano
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

**Fedora**

```bash
sudo dnf install -y curl git nano
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

**Linux Mint**

```bash
sudo apt update
sudo apt install -y git nano docker.io docker-compose-v2
```

**Arch Linux or Manjaro**

```bash
sudo pacman -Syu git nano docker docker-compose docker-buildx
```

**openSUSE**

```bash
sudo zypper install git nano docker docker-compose docker-buildx
```

For other distributions, follow <https://docs.docker.com/engine/install/>.

### Linux step B: Start Docker

```bash
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
```

**Restart your computer.** The second command lets you use Docker without `sudo`. It gives your account administrator-level power, so use it only on a computer you control.

Check that it works:

```bash
docker compose version
```

### Linux step C: Download the app

Choose **one** option.

**Option A: ZIP.** Download it as described in [Windows Option A](#option-a-download-the-zip-no-git-needed), steps 1 and 2. In your file manager, extract it into **Downloads** and rename the folder containing `docker-compose.yml` to `DocumentDesk`.

**Option B: Command.**

```bash
mkdir -p ~/Downloads
cd ~/Downloads
git clone https://github.com/Shaon-12/-Intelligent-Document-desk.git DocumentDesk
```

### Linux step D: Set your two passwords

```bash
cd ~/Downloads/DocumentDesk
[ -f .env ] || printf 'DB_PASSWORD=ChangeThisDb123\nAPI_KEY=ChangeThisApp456\n' > .env
nano .env
```

Replace the two example values with your own, using letters and numbers only. Press **Ctrl + O**, then **Enter** to save, and **Ctrl + X** to close. The two passwords are explained in [Step 4](#step-4-set-your-two-passwords).

## Part 3: Start the app

Do this once now. Later, use [Every day use](#every-day-use).

**Windows:** Open **Docker Desktop** and wait for **Engine running**. Then open PowerShell and run:

```powershell
cd $HOME\Downloads\DocumentDesk
docker compose up --build
```

The first start takes several minutes. When you see `Uvicorn running`, open <http://localhost:8000> in your web browser. **Keep the PowerShell window open.**

**Linux:** run these, then open <http://localhost:8000>.

```bash
cd ~/Downloads/DocumentDesk
docker compose up --build
```

## Part 4: Check that it works

### 1. Enter your App access key

1. Click the **gear icon** (Settings).
2. Click **Advanced**.
3. In **App access key**, type the value you wrote after `API_KEY=`.
4. Click **Save**.

### 2. Upload a test file

Click **Upload documents** and choose an invoice or receipt. When its status changes to **Completed** or **Needs review**, click it. If you see the file and its details, **setup is complete**.

If it shows **Failed**, or a step did not work, see [Solve problems](#solve-problems).

## Part 5: Connect AI (optional)

The app works without AI. AI can read more detail, including the individual items on an invoice.

### Do not mix up the two keys

| | App access key | AI (LLM) API key |
|---|---|---|
| Purpose | Opens your own app | Lets the app use an AI service |
| Where it comes from | You make it up ([Step 4](#step-4-set-your-two-passwords)) | The AI provider's website |
| Where you type it | **Settings > Advanced > App access key** | **Connect AI > API key** |

### Step 1: Get an AI API key

Choose **one** provider. Create an account, add credit if it asks, then create a key and copy it. It is often shown only once.

| Provider | Get your key at |
|---|---|
| OpenAI | <https://platform.openai.com/api-keys> |
| Claude | <https://platform.claude.com/settings/keys> |
| OpenRouter | <https://openrouter.ai/settings/keys> |
| DeepSeek | <https://platform.deepseek.com/api_keys> |
| TokenHarbor | <https://tokenharbor.ai/dashboard> |

A chat subscription (such as ChatGPT Plus or Claude Pro) does not normally include API use.

### Step 2: Connect it

1. In the app, click **Connect AI**. If you do not see that button, click the gear icon.
2. Under **AI provider**, choose the same company that gave you the key. The **API address** fills in automatically.
3. Paste your key in **API key**.
4. Click **Load models from provider**, then choose a model.
5. To read handwriting or poor scans, tick **Model can read images** (the model must support images).
6. Click **Test & save**. Success shows **API connected**.

Never share your API key or put it in a screenshot.

**Privacy:** your document text and page images are sent to the provider. Use only a service your organisation has approved.

### Free option: AI on your own computer (Ollama)

This needs a fairly powerful computer, and Docker needs memory too.

1. Install Ollama from <https://ollama.com/download>.
2. In PowerShell or Terminal, run `ollama pull llama3.2`.
3. In the app, choose **Ollama (local)**.
4. **Change the API address** to `http://host.docker.internal:11434/v1`.
5. In **API key**, type any word, such as `ollama`.
6. Load the models, choose `llama3.2`, and click **Test & save**.

**Linux with Ollama:** one extra setup is needed before you test the connection. In the app folder, run:

```bash
printf 'services:\n  api:\n    extra_hosts: ["host.docker.internal:host-gateway"]\n  worker:\n    extra_hosts: ["host.docker.internal:host-gateway"]\n' > docker-compose.override.yml
sudo systemctl edit ollama
```

In the editor, add these two lines where the comments say your changes go, then save:

```ini
[Service]
Environment="OLLAMA_HOST=0.0.0.0"
```

Then run `sudo systemctl restart ollama` and start the app again. This lets other devices on your network reach Ollama, so make sure your firewall blocks port 11434 from outside.

## Every day use

**Start:** open Docker Desktop (Windows) and wait for **Engine running**. Then run:

- **Windows:** `cd $HOME\Downloads\DocumentDesk`
- **Linux:** `cd ~/Downloads/DocumentDesk`

followed by `docker compose up`, and open <http://localhost:8000>.

**Stop:** Click the PowerShell window and press **Ctrl + C**. Your documents are kept.

### Change your passwords

Stop the app first. Open `.env`:

- **Windows:** `cd $HOME\Downloads\DocumentDesk`, then `notepad .env`
- **Linux:** `cd ~/Downloads/DocumentDesk`, then `nano .env`

**To change the App access key:** edit the value after `API_KEY=`, save, start the app again, and enter the new key in **Settings > Advanced**.

**To change the database password after the first start**, editing the file is not enough. Choose a new password (letters and numbers only), and put it in place of `NewPassword123`:

```bash
docker compose up -d db
docker compose exec db psql -U app -d app -c "ALTER USER app WITH PASSWORD 'NewPassword123';"
```

When it replies `ALTER ROLE`, put the same password after `DB_PASSWORD=` in `.env`, save, and start the app.

## Back up and update

### Back up

With the app running, open a second command window in the app folder and run these one at a time:

```powershell
docker compose exec db pg_dump -U app -d app -f /tmp/db.sql
docker compose cp db:/tmp/db.sql backup-db.sql
docker compose cp api:/srv/data backup-files
```

Move `backup-db.sql` and `backup-files` to a safe place. They can contain private documents and your AI key. Ask your IT support to help restore them.

### Update

1. Back up first.
2. Stop the app with **Ctrl + C**.
3. Get the new version, using the same option you chose in [Step 3](#step-3-download-the-app):
   - **ZIP:** download and extract the new ZIP, then copy its files into `DocumentDesk`, replacing the old ones. Keep your `.env` file.
   - **Git:** run `cd $HOME\Downloads\DocumentDesk`, then `git pull`.
4. Start the app again ([Start](#every-day-use)).

Do not rename or move `DocumentDesk`, or the app may not find your data.

**On Linux**, the back up commands are the same. For a Git update, run `cd ~/Downloads/DocumentDesk`, then `git pull`.

## Solve problems

| What you see | What to do |
|---|---|
| `failed to connect to the docker API` | Open Docker Desktop, wait for **Engine running**, then try again. |
| A message about **WSL** | Open PowerShell as administrator, run `wsl --update`, then restart your computer. |
| `set it` next to `DB_PASSWORD` or `API_KEY` | Repeat [Step 4](#step-4-set-your-two-passwords). |
| `permission denied` for Docker on Linux | Restart after [Linux step B](#linux-step-b-start-docker). |
| `Enter your App access key in Settings → Advanced (this is not the AI API key)` | [Enter your access key](#1-enter-your-app-access-key) again. Capital letters matter. |
| The web page does not open | Check that the command window is still open and shows no errors. |
| AI is not working | Check the provider, API key and model, then click **Test & save**. |

If you still need help, send your support person a screenshot of the error. Hide any passwords or keys first.

## For developers and IT staff

**Run without Docker** (Python 3.12+; Tesseract with Bengali is needed for scans and images):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app
```

On Linux or macOS, use `python3 -m venv .venv` and `source .venv/bin/activate` instead of the first two lines.

**Settings in `.env`**

| Name | Purpose |
|---|---|
| `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` | AI provider. Settings saved in the app override these. |
| `MAX_UPLOAD_MB` | Upload size limit (default 200) |
| `MAX_UNZIPPED_MB` | Largest unzipped Word, Excel or ZIP file (default 500, runs without Docker) |
| `TESSERACT_CMD` | Full path to Tesseract (runs without Docker) |

For Ollama with Docker Desktop, use `http://host.docker.internal:11434/v1`.

**Rebuild the interface** (Node.js 18+): `npm --prefix frontend ci`, then `npm --prefix frontend run build`.

**Tests:** `python -m pytest`

**Delete all stored data:** `docker compose down -v`. This cannot be undone.

API documentation is at <http://localhost:8000/docs>. Send the `X-API-Key` header if a key is set.
