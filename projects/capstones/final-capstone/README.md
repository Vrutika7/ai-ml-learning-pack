# Final capstone

**Weeks:** 47-48 (Phase 7 gate) · **Prerequisite:** Weeks 1-46 complete

The final capstone is intentionally open-ended in topic, but not in
discipline: write the proposal and finalize your success metrics *before*
writing implementation code, exactly like every capstone before this one.

## Problem statement

Your choice — ideally something that showcases the skills you most want a
portfolio reviewer or interviewer to see. Common shapes: a polished version
of an earlier capstone with production hardening, or a genuinely new
project combining classical ML + deep learning + serving.

## Non-goals

State explicitly what you will NOT attempt, and why that line is drawn
where it is (time, scope, hardware).

## Dataset and license

- Source, license, access date, known limitations: ______

## Baseline and success metrics

- Naive baseline and its score: ______
- Success metric(s), justified against the problem: ______
- Target: ______

## Experiment plan

Document what you tried, in order, referencing which phase's techniques
you're applying and why they fit this specific problem.

## Risk / leakage checklist

- [ ] Preprocessing/tuning leakage checks (Weeks 12, 22) applied
- [ ] If deep learning: augmentation/train-only rules (Week 29) applied
- [ ] If GenAI: hallucination audit (Week 38) applied
- [ ] If served: input validation and startup-time model loading (Week 41) applied

Check only the boxes relevant to your chosen problem; delete the rest and
say why they don't apply.

## Reproducibility steps

```bash
# exact commands from a fresh clone
```

## Tests

At least one automated test that would fail if your headline result
regressed.

## Error analysis

Same discipline as every prior capstone — a real pattern, not just a
metric.

## Model / system card

Fill in `templates/model-card.md`, adapted to your project's shape.

## Demo

A working demo (live, recorded, or a clearly written walkthrough someone
outside this project could follow).

## Retrospective

What worked, what didn't, and — since this is the pack's final capstone —
how has your approach to a new ML problem changed since Week 1?

## Scope

- **Basic scope:** ______
- **Stretch scope (optional):** ______

## Definition of done

- [ ] Proposal (this file, filled in) finalized before implementation began
- [ ] Baseline beaten (or gap explained) against the stated success metric
- [ ] Error analysis identifies a real pattern
- [ ] Model/system card is complete and honest
- [ ] A demo exists and is usable by someone outside this project
- [ ] Retrospective is written, including the "how have I changed" reflection
