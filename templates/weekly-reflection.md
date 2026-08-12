# Reflection — Week {{WEEK_NUMBER}}: {{WEEK_TITLE}}

Answer honestly — this file (plus the ledger) is how the adaptation
decision below gets made, and shaming yourself in writing helps nobody.

{{RETRIEVAL_PROMPTS_LIST}}

## Time and confidence

- Actual hours this week: ______ (standard estimate was {{HOURS_STANDARD}})
- Confidence in this week's outcomes (1-5): ______

## Blockers

_What blocked you, and is it resolved?_

## Biggest mistake this week (and what it taught you)

_______

## Evidence this week is actually done

_Link relative repo paths — commits, files, output — not just a feeling._

## Adaptation decision

Choose one and say why:

- [ ] **advance** — {{ADAPT_ADVANCE}}
- [ ] **repeat** — {{ADAPT_REPEAT}}
- [ ] **reduce-scope** — {{ADAPT_REDUCE_SCOPE}}

Reasoning: _______

Then run:

```bash
python tools/update_progress.py --week {{WEEK_NUMBER}} --status completed --confidence <1-5>
```
