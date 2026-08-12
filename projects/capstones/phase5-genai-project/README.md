# Phase 5 project — small GenAI project

**Week:** 38 (Phase 5 gate) · **Prerequisite:** Weeks 33-37 complete

This is Phase 5's gate deliverable — not numbered "Capstone" in the
original spec, but held to the same rigor as one, so it lives alongside
the other capstones.

## Problem statement

Choose one: a RAG assistant over a small document collection, a
structured-data extractor, or a semantic-search-backed Q&A tool. State it
as one sentence.

## Non-goals

State what's explicitly out of scope (e.g. "not multi-turn conversation
memory," "not multi-language support").

## Dataset and license

- Document collection / data source: ______
- License: ______
- Access date: ______

## Baseline and success metric (rubric-based)

Define a rubric (Week 38's evaluation habit) covering at minimum:
factual correctness against retrieved context, relevance, and appropriate
refusal when context doesn't answer the question. Define a naive baseline
(e.g. "always return the top keyword-search result verbatim") to compare
against.

## Experiment plan

Document chunking strategy (Week 37), embedding model choice (Week 35),
and generation model choice (free/local only). Note what you tried and why.

## Risk / leakage checklist (LLM-adapted)

- [ ] Evaluation questions were not used to tune the prompt/pipeline in a
      way that overfits to them specifically
- [ ] The pipeline is tested on at least a few queries it should refuse or
      say "I don't know" to
- [ ] No paid API is required for the basic scope
- [ ] Retrieved context is actually inspected, not assumed correct

## Reproducibility steps

```bash
pip install -e ".[core,genai]"
python projects/capstones/phase5-genai-project/run.py --query "..."
```

## Tests

At least one automated check — e.g. a fixed Q/A pair that must retrieve a
specific expected chunk, or a schema-validation test on structured output.

## Error analysis / hallucination audit

Run 15+ varied queries (Week 38's habit), label each correct/hallucinated/
appropriately-refused, and report the rate honestly.

## Model card (adapted: "system card")

Fill in `templates/model-card.md`, adapting fields for a retrieval+
generation system rather than a single trained model (e.g. "training data"
becomes "document collection + model provenance").

## Demo or API

A small CLI or notebook that takes a query and returns an answer with its
source chunk(s) cited.

## Retrospective

What worked, what didn't, what would you change about chunking, retrieval,
or the rubric with more time?

## Scope

- **Basic scope:** end-to-end RAG (or chosen alternative) on free/local
  tooling, rubric-evaluated, hallucination-audited.
- **Stretch scope (optional):** re-ranking, a second embedding model
  comparison, or a small demo UI.

## Definition of done

- [ ] Rubric is defined before evaluation, not after seeing results
- [ ] >=15 queries audited with an honestly reported hallucination rate
- [ ] Latency is measured and reported
- [ ] Runs entirely on free/local components
- [ ] At least one automated test guards a specific expected behavior
