# Week 3 — Python foundations: syntax, data structures, functions

Phase 1: Python and data foundations 

**Prerequisites:** Week 2 deliverable and Definition of Done
**Playlist label:** n/a (not a Phase 3 week)
**Hours:** 6 min / 10 standard / 15 stretch

## Outcomes

By the end of this week you can:

- Use variables, conditionals, and loops to solve small logic problems
- Choose the right built-in structure (list, tuple, dict, set) for a given problem
- Write functions with default arguments, `*args`/`**kwargs`, and docstrings
- Read a Python traceback and identify the failing line and exception type

## Theory hint

Lists are ordered and mutable (good for sequences you'll change); tuples are ordered and immutable (good for fixed records); dicts map keys to values (good for lookups); sets store unique items (good for membership tests and dedup). Functions exist to name and reuse a piece of logic — if you copy-paste code twice, it probably wants to be a function.

## Resources

- **[official-companion]** [Perfect-Roadmap-To-Learn-Data-Science-In-2025 (Krish Naik)](https://github.com/krishnaik06/Perfect-Roadmap-To-Learn-Data-Science-In-2025) — Follow this repo's Python-basics ordering for Weeks 3-4. (verification: `verified`, checked 2026-08-12)
- **[supplementary]** [Python official tutorial, Ch. 3-4](https://docs.python.org/3/tutorial/) — Canonical, free, always up to date. (verification: `verified`, checked 2026-08-12)

## Labs

### Lab 1: Data structure drills (concept)

- **Objective:** Given 6 small problems (word frequency count, dedup a list, invert a dict, etc.), pick and justify the structure used for each.
- **Dataset:** small hardcoded lists/strings
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 2h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** fit any scaler/encoder only on the training split before touching validation/test data

### Lab 2: Contact book CLI (applied)

- **Objective:** Build a command-line contact book (add/find/delete) backed by a dict, with functions for each operation and basic input validation.
- **Dataset:** none — user-entered data
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 3h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** not applicable — this lab has no train/validation/test split


See `lab-01.ipynb` / `lab-02.py` in this folder for the starter files.

## Retrieval practice

5 questions in `quiz.md` — answer them from memory first, then check your
notes. Answers live in `quiz.md`'s answer section (kept separate so you can
self-test honestly).

## Common failure modes

- Using a list where a dict lookup would be O(1) instead of O(n) — fine at small scale, a trap later.
- Mutating a list while iterating over it, silently skipping or duplicating elements.

## Deliverable

`contact_book.py` committed with 3+ functions and a short `lab-report.md` explaining your structure choices.

## Definition of done

- All 6 data-structure drills have a one-line justification
- Contact book supports add/find/delete without crashing on bad input
- Code runs with `python contact_book.py` with no unhandled exceptions

## Stretch task (optional — never blocks advancing)

Add a 'save to JSON file' feature so the contact book persists between runs.

## This week's loop

1. **Plan** — re-read the outcomes and prerequisites above.
2. **Learn** — work through the resources; write `theory-notes.md` in your own words.
3. **Build** — `lab-01` (guided) then `lab-02` (partially blank).
4. **Test** — `quiz.md` retrieval questions + your lab's own tests/assertions.
5. **Explain** — fill in `templates/algorithm-card.md` for this week's core idea, if applicable.
6. **Reflect** — fill in `reflection.md`.
7. **Adapt** — record your advance / repeat / reduce-scope decision in `reflection.md`, then run:

```bash
python tools/update_progress.py --week 3 --status completed --confidence <1-5>
python tools/build_dashboard.py
```
