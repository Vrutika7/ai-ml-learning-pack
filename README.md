# AI/ML Learning Generator Pack

A self-contained, GitHub-ready, 48-week curriculum for going from **absolute
beginner** to **job/portfolio-ready AI/ML practitioner**, anchored to Krish
Naik's Hindi Machine Learning playlist for the classical-ML phase and
extended through deep learning, NLP/LLMs, and MLOps using his official
roadmap repositories and free supplementary material.

This isn't just a reading list — it's a generator: `curriculum.yaml` holds
structured data for all 48 weeks, and a small Python CLI in `tools/`
materializes week folders, tracks your progress in a machine-readable
ledger, and rebuilds a dashboard, without ever overwriting your notes.

## Start here

New to this pack? Read [START-HERE.md](START-HERE.md) — it has the exact
commands to install and begin Week 1.

## What's in this repo

```text
learner-profile.yaml   Your editable defaults (pace, goals, budget, hardware)
curriculum.yaml        All 48 weeks: outcomes, resources, labs, quizzes, DoD
ROADMAP.md             Human-readable phase-by-phase map
weeks/week-01..04/      Fully materialized starter weeks + capstone specs
projects/capstones/     The 4 capstone specifications
templates/              Reusable templates the generator fills in
tools/                  generate_week.py, update_progress.py, build_dashboard.py, validate_pack.py
progress/               ledger.yaml (machine-readable) + dashboard.md (human-readable)
resources/              Reference links, with verification status per entry
setup/                  Install, free-tools list, troubleshooting
tests/                  pytest suite validating curriculum + generator behavior
```

## The weekly loop

Every week follows the same seven-step loop, so the *pattern* becomes
automatic even as the *topic* changes:

1. **Plan** — review prerequisites, set the week's measurable outcomes.
2. **Learn** — watch/read, write notes in your own words.
3. **Build** — guided lab, then a partially-blank lab.
4. **Test** — retrieval questions + code tests/reproducible output.
5. **Explain** — a short teach-back or algorithm card.
6. **Reflect** — log time, confidence, blockers, mistakes.
7. **Adapt** — choose `advance`, `repeat`, or `reduce-scope` for next week.

Every 4th week is a lighter review/integration week with a cumulative quiz
and a mini-project instead of new theory. Every phase ends with a gate:
stretch tasks are optional and never block advancing; the core Definition
of Done does.

## The 7 phases (48 weeks)

See [ROADMAP.md](ROADMAP.md) for the full phase-by-phase breakdown, gates,
and capstones.

| Phase | Weeks | Focus |
|---|---|---|
| 0 | 1-2 | Orientation and tools |
| 1 | 3-8 | Python and data foundations |
| 2 | 9-12 | Math, statistics, problem framing |
| 3 | 13-24 | Classical ML (anchored to the Krish Naik playlist) |
| 4 | 25-32 | Deep learning |
| 5 | 33-38 | NLP, LLMs, generative AI |
| 6 | 39-44 | MLOps and production AI |
| 7 | 45-48 | Advanced practice and portfolio |

## Why Krish Naik's playlist, and how it's used

The playlist (https://www.youtube.com/playlist?list=PLTDARY42LDV7WGmlzZtY-w9pemyPrKNUZ)
is the **primary reference for Phase 3 only** — it is not treated as a
complete beginner-to-advanced curriculum. Phase 3 weeks are labeled
`krish-naik-core` (topics the official companion repo confirms) or
`supplementary-extension` (added topics like KNN, boosting, clustering,
PCA, leakage, imbalance, calibration). See
[resources/README.md](resources/README.md) for the full reference set and
[resources/VERIFY-PLAYLIST.md](resources/VERIFY-PLAYLIST.md) for the
one-time manual metadata check this pack could not automate.

## Free-first, CPU-first

Every required tool is free; every paid API mentioned anywhere in this pack
is optional and has a free/local fallback. See
[setup/FREE-TOOLS.md](setup/FREE-TOOLS.md).

## Tracking progress

```bash
python tools/update_progress.py --week 1 --status in-progress --hours 2.5
python tools/update_progress.py --week 1 --status completed --confidence 4
python tools/build_dashboard.py
```

This updates `progress/ledger.yaml` (atomic, diff-friendly) and regenerates
`progress/dashboard.md`. See [progress/README.md](progress/README.md) for
the full status model and suggested Git rhythm (weekly branches, small
commits, self-review PRs, a weekly-check-in issue).

## License

Original code and templates in this repository are MIT-licensed — see
[LICENSE](LICENSE). Linked videos, docs, and datasets keep their own
licenses; none of that content is copied into this repo.
