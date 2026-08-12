# Capstone 3 — Tested, containerized, documented ML service

**Week:** 44 (Phase 6 gate) · **Prerequisite:** Weeks 39-43 complete

## Problem statement

Re-serve a model from Capstone 1 or 2 (or a new small model) as a proper
service: "Serve predictions for `<use case>` via a documented API."

## Non-goals

State what's out of scope (e.g. "not horizontally scaled," "not using a
managed cloud deployment").

## Dataset and license

Same as the underlying capstone's model — cite it here too for a
self-contained README.

## Baseline and success metric

The "baseline" here is largely operational: does the service correctly
serve the underlying model's known-good predictions, reliably, with clear
error handling for bad input.

## Experiment plan

Not applicable in the modeling sense — instead, document your
architecture decisions: why FastAPI, why this base Docker image, what CI
checks you chose and why.

## Risk / leakage checklist (adapted for serving)

- [ ] Model is loaded once at startup, not per-request
- [ ] Invalid input returns a clear validation error (422), not a 500
- [ ] No secrets/credentials committed (check `.env` is gitignored, only
      `.env.example` is tracked)
- [ ] Container image doesn't bundle raw training data unnecessarily

## Reproducibility steps

```bash
docker build -t ml-service .
docker run -p 8000:8000 ml-service
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{...}"
```

## Tests

`pytest` tests for the FastAPI endpoint (valid input, invalid input, and
at least one edge case), run automatically by the CI workflow from Week 43.

## Error analysis

If the underlying model has known failure patterns (from Capstone 1/2's
error analysis), document how the service surfaces or guards against them
(e.g. a confidence threshold, a documented limitation in the API docs).

## Model card

Reuse/extend the underlying capstone's model card; add a short "serving"
section (latency, expected request format, rate limits if any).

## Demo or API

The FastAPI endpoint itself, plus the Week 41 Streamlit/Gradio demo wired
to call it instead of the model directly.

## Monitoring / deployment plan

Name concrete checks for data quality, drift, and performance (Week 44's
core topic) — not just the concepts in the abstract. State your chosen
deployment architecture and which free/local components satisfy it.

## Retrospective

What worked, what didn't, what would you productionize differently next?

## Scope

- **Basic scope:** FastAPI endpoint + Pydantic validation + Dockerfile +
  passing CI (tests + lint + type checks) + a written monitoring plan.
- **Stretch scope (optional):** `docker-compose` running API + demo UI
  together, or a scheduled script logging daily prediction-input stats.

## Definition of done

- [ ] Service builds and runs via `docker build && docker run`
- [ ] Endpoint validates input correctly and returns clear errors
- [ ] CI (Week 43's workflow) passes on this project's tests/lint/types
- [ ] Monitoring plan names concrete checks, not abstractions
- [ ] Model/system card documents the served model's known limitations
