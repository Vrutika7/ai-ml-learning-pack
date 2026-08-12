# Week {{WEEK_NUMBER}} — {{WEEK_TITLE}}

Phase {{PHASE_NUMBER}}: {{PHASE_NAME}} {{REVIEW_BADGE}}{{GATE_BADGE}}

**Prerequisites:** {{PREREQUISITES}}
**Playlist label:** {{PLAYLIST_LABEL}}
**Hours:** {{HOURS_MIN}} min / {{HOURS_STANDARD}} standard / {{HOURS_STRETCH}} stretch

## Outcomes

By the end of this week you can:

{{OUTCOMES_LIST}}

## Theory hint

{{THEORY_HINT}}

## Resources

{{RESOURCES_LIST}}

## Labs

{{LABS_LIST}}

See `lab-01.ipynb` / `lab-02.py` in this folder for the starter files.

## Retrieval practice

5 questions in `quiz.md` — answer them from memory first, then check your
notes. Answers live in `quiz.md`'s answer section (kept separate so you can
self-test honestly).

## Common failure modes

{{FAILURE_MODES_LIST}}

## Deliverable

{{DELIVERABLE}}

## Definition of done

{{DOD_LIST}}

## Stretch task (optional — never blocks advancing)

{{STRETCH_TASK}}

## This week's loop

1. **Plan** — re-read the outcomes and prerequisites above.
2. **Learn** — work through the resources; write `theory-notes.md` in your own words.
3. **Build** — `lab-01` (guided) then `lab-02` (partially blank).
4. **Test** — `quiz.md` retrieval questions + your lab's own tests/assertions.
5. **Explain** — fill in `templates/algorithm-card.md` for this week's core idea, if applicable.
6. **Reflect** — fill in `reflection.md`.
7. **Adapt** — record your advance / repeat / reduce-scope decision in `reflection.md`, then run:

```bash
python tools/update_progress.py --week {{WEEK_NUMBER}} --status completed --confidence <1-5>
python tools/build_dashboard.py
```
