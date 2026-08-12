# Capstone 2 — Image or text deep-learning project

**Week:** 32 (Phase 4 gate) · **Prerequisite:** Weeks 25-31 complete

## Problem statement

Choose an image classification task (extending Week 29) or a text/sequence
task (extending Weeks 30-31). State it as one sentence: "Predict
`<target>` from `<image/text input>` for `<use case>`."

## Non-goals

State explicitly what's out of scope (e.g. "not real-time inference," "not
handling more than N classes").

## Dataset and license

- Source: ______ (small free dataset — `torchvision.datasets`, a small
  Hugging Face `datasets` entry, or similar; CPU-feasible size)
- License: ______
- Access date: ______
- Known limitations: ______

## Baseline and success metric

- Naive baseline (e.g. predict the majority class, or a simple non-deep
  baseline like Week 33's TF-IDF+logistic-regression if this is a text
  task) and its score: ______
- Chosen metric(s), justified: ______

## Experiment plan

Document your architecture choice and at least 3-4 logged experiment
variants (e.g. with/without augmentation, from-scratch vs. transfer
learning, different learning rates) — reuse Week 32's experiment-log habit.
Include your loss curves (train vs. validation).

## Risk / leakage checklist

- [ ] Train/validation/test split respects any grouping (e.g. multiple
      images per subject don't span splits)
- [ ] Data augmentation applied only to the training split
- [ ] No test-set peeking during hyperparameter selection
- [ ] Random seed fixed and recorded for the reported run

## Reproducibility steps

```bash
pip install -e ".[core,deeplearning]"
python projects/capstones/capstone-2-deep-learning/train.py --seed 42
```

## Tests

At least one automated check — e.g. a smoke test that the model's forward
pass produces the expected output shape, and/or a regression test that a
saved checkpoint's evaluation metric doesn't silently drop below a floor.

## Error analysis

Review misclassified/poorly-predicted examples (Week 29's practice) and
report any pattern — a visual quality, a class confusion pair, a length
bucket for text.

## Model card

Fill in `templates/model-card.md` as `model-card.md` in this folder.

## Demo or API

Optional — a simple script that loads the saved checkpoint and predicts on
one new example is enough.

## Retrospective

What worked, what didn't, what would you try next with more time/compute?

## Scope

- **Basic scope:** one architecture, documented experiments (3-4 runs),
  justified metric, error analysis, model card.
- **Stretch scope (optional):** transfer learning comparison, a second
  architecture, or a small Gradio demo (Phase 6 preview).

## Definition of done

- [ ] Baseline implemented and beaten (or the gap explained)
- [ ] 3-4+ experiment variants logged with config + metrics
- [ ] Train/validation loss curves included and interpreted
- [ ] Error analysis identifies at least one real pattern
- [ ] Model card is complete and honest about limitations
- [ ] Training reproduces from a fresh environment with a fixed seed
