# Install

Everything here is free. You need about 15 minutes and 2-3 GB of disk space
for the base setup (deep-learning and GenAI extras are larger and optional
until you reach those phases).

## 1. Prerequisites

- **Git** — https://git-scm.com/downloads
- **VS Code** (or any editor) — https://code.visualstudio.com/
- **Python 3.11+** — https://www.python.org/downloads/

Verify:

```bash
git --version
python --version   # or python3 --version
```

## 2. Clone / open the repo

```bash
git clone <your-fork-or-repo-url> ai-ml-learning-pack
cd ai-ml-learning-pack
```

If you generated this pack locally, you already have it — just `cd` into it.

## 3. Create a virtual environment

### Option A — `uv` (fastest, recommended)

Install uv once: https://docs.astral.sh/uv/getting-started/installation/

```bash
uv venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

uv pip install -e ".[core,dev]"
```

### Option B — `venv` + `pip` (always works)

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[core,dev]"
```

**macOS / Linux (bash/zsh)**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[core,dev]"
```

### Option C — Google Colab (no local install)

Open any `weeks/week-XX/lab-*.ipynb` in Colab (File > Upload notebook, or
open directly from a GitHub URL once you push this repo). Colab already has
numpy/pandas/scikit-learn/torch preinstalled — you can skip straight to the
lab. Use `!pip install <package>` in a cell for anything missing.

## 4. Verify the base install

```bash
python tools/validate_pack.py
pytest -q
```

Both should pass with zero failures on a fresh clone.

## 5. Add phase-specific dependencies when you reach them

```bash
pip install -e ".[deeplearning]"   # Phase 4
pip install -e ".[genai]"          # Phase 5
pip install -e ".[mlops]"          # Phase 6
```

You do **not** need all of these on day one. Installing them lazily keeps
the beginner setup light.

## 6. Optional free GPU (Phase 4 onward)

- **Google Colab**: colab.research.google.com — free T4 GPU sessions, time-limited.
- **Kaggle Notebooks**: kaggle.com/code — free GPU quota per week, no local setup.

Neither is required; every lab in this pack runs on CPU, just slower.

## 7. Low-RAM / low-disk mode

See setup/TROUBLESHOOTING.md for a reduced install path if you're on a
machine with < 8 GB RAM or limited disk.

## Next step

Read [START-HERE.md](../START-HERE.md), then run:

```bash
python tools/generate_week.py --week 1
```
