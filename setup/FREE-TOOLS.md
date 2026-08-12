# Free toolchain

Every tool in this pack is free, and every paid option mentioned has a free
or local fallback listed next to it. Nothing in the required 48-week path
needs a paid subscription or cloud spend.

| Category | Tool | Free tier / notes |
|---|---|---|
| Version control | Git + GitHub | Free for public and private repos |
| Editor | VS Code | Free, open-source core |
| Language | Python 3.11+ | Free |
| Package manager | `uv` (or `venv`+`pip`) | Free |
| Notebooks | JupyterLab | Free, runs locally or in Colab |
| Data/ML core | NumPy, pandas, Matplotlib, Seaborn, SciPy, statsmodels, scikit-learn | Free, open-source |
| Deep learning | PyTorch | Free, CPU build works everywhere |
| NLP/LLM | Hugging Face Transformers & Datasets | Free tier of hosted inference; models run locally too |
| Vector search | A free/local vector store (e.g. FAISS or Chroma, your choice in Week 34-35) | Free, local |
| Experiment tracking | MLflow | Free, self-hosted (local file store by default) |
| Data/model versioning (optional) | DVC | Free, open-source |
| Serving | FastAPI + Uvicorn | Free |
| Demo UI | Streamlit or Gradio | Free |
| Containers | Docker Desktop (or Podman) | Free for personal/small business use |
| CI | GitHub Actions | Free minutes for public repos; free tier for private |
| Free GPU compute (optional) | Google Colab, Kaggle Notebooks | Free tier, time/quota limited |
| Local LLM (optional) | Ollama | Free, runs open models on your own machine |

## Paid services mentioned anywhere in this pack

| Paid option | Where it appears | Free/local alternative |
|---|---|---|
| Hosted LLM APIs (OpenAI, Anthropic, etc.) | Phase 5 GenAI project | Hugging Face free inference or a small local model via Ollama |
| Cloud GPU (AWS/GCP/Azure) | Not required anywhere | Colab / Kaggle free GPU, or CPU-only training with smaller models/epochs |
| Managed MLflow/Kubernetes hosting | Not required anywhere | Local MLflow file store; Docker Compose for multi-container demos |

If a lab happens to mention a paid API, treat it as **optional**: the lab's
"basic scope" must work without it, and the paid path is only ever a stretch
task.

## Verified vs. topic-level links

Video and repository links in `resources/` are labeled:

- `primary` — the anchor curriculum source (Krish Naik's Hindi ML playlist)
- `official-companion` — Krish Naik's own repos that extend the path
- `supplementary` — free third-party docs/tutorials added to fill gaps

See `resources/krish-naik-playlist.yaml` and `resources/VERIFY-PLAYLIST.md`
for which individual video entries still need manual verification.
