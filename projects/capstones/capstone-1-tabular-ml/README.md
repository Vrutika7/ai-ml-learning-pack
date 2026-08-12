# Capstone 1 — Reproducible tabular ML project

**Week:** 24 (Phase 3 gate) · **Prerequisite:** Weeks 13-23 complete

## Problem statement

Pick a real prediction problem on tabular data (regression or
classification) — your Phase-3 carry-through dataset (from Week 13) is a
safe default, or choose a fresh one if you want a cleaner portfolio story.
State the problem as a single sentence: "Predict `<target>` from `<inputs>`
for `<use case>`."

## Non-goals

State explicitly what this capstone will NOT attempt (e.g. "not
optimizing for production latency," "not handling concept drift" —
that's Phase 6/7's job).

## Dataset and license

- Source: ______ (e.g. scikit-learn built-in, UCI, OpenML — no
  authentication-gated downloads)
- License: ______
- Access date: ______
- Known limitations: ______ (size, label noise, representativeness)

## Baseline and success metric

- Naive baseline (predict mean / majority class) and its score: ______
- Chosen metric(s) — justified against the problem, not chosen by default
  (see Week 15/17's metric-choice reasoning): ______
- Target to beat the baseline by: ______

## Experiment plan

At minimum, compare **2+ model families** from Weeks 14-23 (e.g. ridge
regression vs. random forest, or logistic regression vs. gradient
boosting), each tuned via cross-validation. Document what you tried, in
order, and why.

## Risk / leakage checklist

- [ ] Preprocessing (`ColumnTransformer`/scalers/encoders) fit on training
      fold only, wrapped in a `Pipeline`
- [ ] Hyperparameter search nested correctly inside cross-validation
- [ ] No feature that encodes the target indirectly (e.g. a post-outcome
      field)
- [ ] Class imbalance addressed if present (Week 22), or explicitly
      confirmed not to apply
- [ ] Final test-set score computed exactly once, after model selection is
      finished

## Reproducibility steps

```bash
# fill in the exact commands that reproduce your headline result
# from a fresh clone, e.g.:
pip install -e ".[core]"
python projects/capstones/capstone-1-tabular-ml/run.py
```

Fix and record every random seed used.

## Tests

At least one automated check (a `pytest` test or a script assertion) that
would fail if your pipeline's headline metric regressed below the baseline.

## Error analysis

Identify the 10 worst-predicted examples. Is there a pattern (a feature
range, a subgroup, missing data)? Write it up — this is graded as part of
the Definition of Done, not optional polish.

## Model card

Fill in `templates/model-card.md` (copy it into this folder as
`model-card.md`) — intended use, performance, evaluation data, fairness
notes if relevant, limitations, caveats.

## Demo or API

Optional at this stage (Phase 6 formalizes serving) — a simple
`predict(input_dict) -> prediction` function is enough to preview it.

## Retrospective

What worked, what didn't, what would you do differently with more time?

## Scope

- **Basic scope:** baseline + 2 tuned model families + justified metric +
  error analysis + model card, fully reproducible.
- **Stretch scope (optional):** a 3rd model family, SHAP-based
  explainability, or a simple `predict()` wrapper as a Phase 6 preview.

## Definition of done

- [ ] Baseline implemented and beaten (or the gap explained)
- [ ] 2+ tuned model families compared fairly
- [ ] Metric choice justified against the stated problem
- [ ] Error analysis identifies at least one real pattern
- [ ] Model card is complete and honest about limitations
- [ ] Pipeline reproduces from a fresh clone with fixed seeds
- [ ] At least one automated test guards the headline result
