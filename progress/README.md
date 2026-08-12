# Progress tracking

Two files do all the work:

- **`ledger.yaml`** — machine-readable, one record per week. Edit it only
  through `tools/update_progress.py` (validated, atomic writes) — don't
  hand-edit it, so it stays consistent and diff-friendly.
- **`dashboard.md`** — human-readable, regenerated from the ledger by
  `tools/build_dashboard.py`. Also don't hand-edit; re-run the script.
- **`skills-matrix.md`** — a lightweight, hand-maintained self-assessment
  you update occasionally (not every week) to track which skills feel solid.

## Status model

| Status | Meaning |
|---|---|
| `not-started` | Default; nothing logged yet |
| `planned` | You've decided when you'll start it |
| `in-progress` | Actively working on it |
| `blocked` | Stuck on something specific — log it with `--blocker` |
| `needs-review` | Done-ish, but you're unsure it meets the Definition of Done |
| `completed` | Definition of Done met |
| `skipped-with-reason` | Deliberately skipped, with a stated `--reason` |

## Fields tracked per week

week, phase, status, planned/actual hours, theory/lab/quiz/teach-back/project
completion flags, quiz score, confidence (1-5), blockers, evidence links
(relative repo paths), reflection summary, adaptation decision, completion
date. See `tools/update_progress.py --help` for every flag.

## Commands

```bash
python tools/update_progress.py --week 3 --status in-progress --hours 1.5
python tools/update_progress.py --week 3 --status blocked --blocker "pandas merge keeps duplicating rows"
python tools/update_progress.py --week 3 --status completed --confidence 4 --evidence weeks/week-03/contact_book.py
python tools/update_progress.py --week 5 --status skipped-with-reason --reason "already fluent in NumPy from prior job"
python tools/build_dashboard.py
```

## Git rhythm

- **Branch per week:** `week/03-python-foundations` (phase-week-slug).
- **Small commits** for notes, labs, tests, and reflection separately —
  easier to review, easier to revert one piece if needed.
- **Self-review PR:** open a PR from the week branch into `main` even
  solo — the diff view is a useful second look before merging.
- **Issue per week for check-in/blockers:** use
  `.github/ISSUE_TEMPLATE/weekly-check-in.md` (or `blocker.md` if you get
  stuck) — closing the issue is a natural "this week is done" signal.
- **Merge only when this week's core Definition of Done is met** —
  stretch tasks never gate the merge.

### Example commit messages

```text
Week 3: contact book CLI with add/find/delete
Week 3: theory notes — data structures
Week 3: retrieval quiz attempt (4/5)
Week 3: reflection — advance to Week 4
```

### GitHub Projects-friendly issue checklist

Paste this into a weekly check-in issue (or use the template directly):

```markdown
- [ ] Plan reviewed
- [ ] Theory notes written in my own words
- [ ] Lab 1 (guided) complete
- [ ] Lab 2 (partially blank) complete
- [ ] Retrieval quiz attempted from memory
- [ ] Teach-back / algorithm card written (if applicable)
- [ ] Reflection filled in
- [ ] Adaptation decision recorded
- [ ] Deliverable committed
```

A GitHub Project board or the `gh` CLI are optional enhancements — nothing
here requires either.
