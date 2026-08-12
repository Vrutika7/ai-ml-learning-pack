# Resources

This pack anchors its classical-ML phase (Phase 3, Weeks 13-24) to Krish
Naik's Hindi Machine Learning playlist, and extends before/after it using
his official roadmap repositories plus free supplementary material.

## Reference set

| # | Resource | Label | Link |
|---|---|---|---|
| 1 | Krish Naik — Hindi Machine Learning playlist | `primary` | https://www.youtube.com/playlist?list=PLTDARY42LDV7WGmlzZtY-w9pemyPrKNUZ |
| 2 | "Introduction To Machine Learning Algorithms In Hindi" (playlist video 1) | `primary` | https://www.youtube.com/watch?v=7uwa9aPbBRU |
| 3 | Machine-Learning-Algorithms-Materials repo | `official-companion` | https://github.com/krishnaik06/Machine-Learning-Algorithms-Materials |
| 4 | Complete-RoadMap-To-Learn-AI repo | `official-companion` | https://github.com/krishnaik06/Complete-RoadMap-To-Learn-AI |
| 5 | Perfect-Roadmap-To-Learn-Data-Science-In-2025 repo | `official-companion` | https://github.com/krishnaik06/Perfect-Roadmap-To-Learn-Data-Science-In-2025 |

Every other link used in `curriculum.yaml` (official docs, free tutorials,
dataset sources) is labeled `supplementary` at the point of use, with an
access date, so you always know how load-bearing a resource is.

## How the playlist is used

- The playlist is treated as the **primary reference for the classical
  machine-learning phase only** (Phase 3), not as a complete beginner-to-
  advanced curriculum — deep learning, NLP/LLMs, and MLOps come from the
  roadmap repos and free official docs instead.
- Krish Naik's general topic order is preserved where practical; see
  `curriculum.yaml`'s `playlist_label` field on each Phase 3 week
  (`krish-naik-core` vs `supplementary-extension`).
- The companion repo (`Machine-Learning-Algorithms-Materials`) confirms the
  minimum core sequence used to design Phase 3: ML fundamentals, train/val/
  test splits, cross-validation, linear regression, MAE/MSE/RMSE/R²/adjusted
  R², ridge/lasso, logistic regression, Naive Bayes, decision trees with
  pre/post-pruning, random forest (regression + classification), and SVR.
- Topics beyond that confirmed set (KNN, SVM classification, boosting,
  clustering, PCA, leakage, imbalance, calibration, interpretation,
  reproducibility) are added as clearly labeled `supplementary-extension`
  topics — see Phase 3 weeks in `curriculum.yaml`.

## Verification status

Automated access to YouTube's playlist metadata (exact video titles, IDs,
and positions) was attempted while building this pack and did not return
enumerable per-video data (YouTube renders playlist contents client-side,
which blocks simple automated fetches). Per this pack's own rule against
inventing video titles/IDs/positions, every playlist-linked entry in
`resources/krish-naik-playlist.yaml` uses the **playlist-level URL** and is
marked `verification_status: needs-manual-check`. See
`resources/VERIFY-PLAYLIST.md` for the one-time manual check you should do.

This does not block starting the pack — Week 1's content does not depend
on knowing exact video ordering, and by the time you reach Phase 3 (Week
13) you'll have already opened the playlist multiple times in Phase 0-2.

## Licensing and copyright

- No instructor notes, transcripts, or slide content are copied into this
  repository — only original summaries and links.
- Datasets used in labs are limited to those with permissive/open licenses
  (scikit-learn built-ins, UCI, OpenML, Hugging Face `datasets`, or Kaggle
  datasets that don't require authentication). Each lab records its
  dataset's source and license in its README.
- No large or raw datasets are committed to Git — see `.gitignore`.
