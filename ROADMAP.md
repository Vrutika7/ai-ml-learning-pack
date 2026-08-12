# Roadmap

The full machine-readable version of this is `curriculum.yaml`. This file is
the human-readable map: phases, gates, capstones, and the optional branches
after Week 48. Review weeks (lighter theory, backlog recovery, cumulative
quiz, mini-project) land every 4th week: **4, 8, 12, 16, 20, 24, 28, 32, 36,
40, 44, 48**. Stretch tasks are always optional and never block advancing —
only each week's core Definition of Done does.

## Phase 0 — Orientation and tools (Weeks 1-2)

How AI/ML/DL/GenAI/DS relate; terminal, VS Code, Python, Jupyter, Git/GitHub;
a first reproducible script. **Gate (Week 2):** venv + Jupyter + 2 Git
commits, explained without notes.

## Phase 1 — Python and data foundations (Weeks 3-8)

Python syntax/OOP -> NumPy -> pandas -> Matplotlib/Seaborn + EDA -> SQL
essentials. Review weeks: 4, 8. **Gate (Week 8):** end-to-end EDA capstone
on a new public dataset, presented for a non-technical reader.

## Phase 2 — Math, statistics, and problem framing (Weeks 9-12)

Linear algebra/calculus intuition -> probability & Bayes -> descriptive
stats, CIs, hypothesis tests, correlation vs. causation -> framing ML
problems, baselines, leakage, CV. Review week: 12 (also phase gate).
**Gate (Week 12):** integration assessment using both reasoning and code.

## Phase 3 — Classical ML, Krish Naik anchored (Weeks 13-24)

The playlist (https://www.youtube.com/playlist?list=PLTDARY42LDV7WGmlzZtY-w9pemyPrKNUZ)
is the primary reference here, and only here — not for the whole pack. Order:
taxonomy -> linear regression -> regression metrics -> polynomial/ridge/
lasso/elastic net -> logistic regression -> Naive Bayes/KNN -> decision
trees & pruning -> random forests -> SVM/SVR & gradient boosting ->
preprocessing/imbalance/calibration/tuning -> unsupervised (k-means/
hierarchical/DBSCAN/PCA). Review weeks: 16, 20, 24.
**Gate (Week 24) = Capstone 1:** reproducible tabular ML project, model
card, error analysis.

Weeks labeled `krish-naik-core` are confirmed by the official companion
repo; `supplementary-extension` weeks (KNN, gradient boosting, imbalance,
calibration, clustering, PCA) fill gaps the playlist alone doesn't cover.
See `resources/README.md`.

## Phase 4 — Deep learning (Weeks 25-32)

Tensors/autograd/backprop -> PyTorch training loops -> MLPs, activations,
regularization -> CNNs, augmentation, transfer learning -> sequence models
& embeddings -> attention/transformers -> experiment tracking. Review
weeks: 28, 32. **Gate (Week 32) = Capstone 2:** documented image or text
deep-learning project.

## Phase 5 — NLP, LLMs, and generative AI (Weeks 33-38)

Classical NLP (TF-IDF) -> transformers & Hugging Face inference ->
embeddings, semantic search, vector stores -> prompt design, structured
output, safety -> local/free RAG -> LLM evaluation & hallucination
analysis. Ollama is optional based on hardware; every paid API has a
free/local fallback. Review week: 36. **Gate (Week 38):** small GenAI
project with a rubric-based evaluation and reported latency.

## Phase 6 — MLOps and production AI (Weeks 39-44)

Packaging/logging/testing/lint/type-checks -> MLflow (+ optional DVC) ->
FastAPI + Streamlit/Gradio demo -> Docker -> GitHub Actions CI ->
monitoring concepts & deployment architecture. Review weeks: 40, 44.
**Gate (Week 44) = Capstone 3:** tested, containerized, documented ML
service.

## Phase 7 — Advanced practice and portfolio (Weeks 45-48)

Responsible AI (fairness/privacy/security/explainability/cards) -> system-
design tradeoffs & reproducibility audit -> final capstone (proposal ->
implementation -> evaluation -> demo) -> portfolio cleanup, interview
practice, OSS contribution plan, next-12-week roadmap. Review week: 48.
**Gate (Week 48) = Final Capstone + pack retrospective.**

## Optional branches after Week 48

Pick one (or none) based on what your final-capstone experience pointed
toward — none of these are forced:

- **Computer vision** — object detection/segmentation, deployment on
  edge/mobile-sized models.
- **NLP / LLM engineering** — fine-tuning, agentic tool use, evaluation at
  scale.
- **Recommender systems / time series** — sequence-aware evaluation,
  cold-start, forecasting-specific leakage risks.
- **MLOps** — feature stores, orchestration (e.g. Airflow/Prefect), scaled
  monitoring.
- **AI agents** — multi-step tool-using agents, planning, agent evaluation.

Each branch deserves its own ~12-week plan once you reach it — this pack
intentionally does not pre-write one, since the right depth depends on
what Week 47-48 taught you about your own interests.
