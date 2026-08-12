# {{PROJECT_NAME}}

## Problem statement

_What are you trying to predict/generate/retrieve, and for whom?_

## Non-goals

_What is explicitly out of scope for this project?_

## Dataset

- Source: ______
- License: ______
- Access date: ______
- Known limitations: ______

## Baseline and success metrics

- Naive baseline: ______ -> score: ______
- Success metric(s) and target: ______
- Why this metric fits the problem: ______

## Experiment plan

_What did you try, in what order, and why?_

## Risk / leakage checklist

- [ ] Preprocessing fit only on training data
- [ ] No target leakage through a feature that encodes the label indirectly
- [ ] Time-ordering respected if the data is sequential
- [ ] Train/validation/test boundaries documented and enforced

## Reproducibility steps

```bash
# exact commands to reproduce this project's headline result, from a fresh clone
```

## Tests

_What automated checks confirm this project's core claims?_

## Error analysis

_Where does the final model/system fail, and is there a pattern?_

## Demo or API

_Link or instructions, if relevant._

## Retrospective

_What worked, what didn't, what would you do differently?_

## Scope

- **Basic scope:** ______ (this must work without any paid API/service)
- **Stretch scope:** ______ (optional, clearly labeled)
