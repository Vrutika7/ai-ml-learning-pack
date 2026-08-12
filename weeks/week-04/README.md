# Week 4 — Review: exceptions, OOP essentials, and your first mini-project

Phase 1: Python and data foundations  — **Review week**

**Prerequisites:** Week 3 deliverable and Definition of Done
**Playlist label:** n/a (not a Phase 3 week)
**Hours:** 6 min / 10 standard / 15 stretch

## Outcomes

By the end of this week you can:

- Raise and catch specific exceptions with `try`/`except`/`finally`
- Define a class with `__init__`, instance methods, and instance attributes
- Explain when a class is a better fit than a dict of functions
- Integrate Weeks 1-3 skills into one small working program
- Diagnose and fix at least one bug using the traceback alone

## Theory hint

A class bundles data (attributes) with the behavior that acts on it (methods) — reach for one when you find yourself passing the same dict/tuple into every function in a module. Exceptions let you handle 'expected failure' (bad user input, missing file) differently from 'this should never happen' bugs.

## Resources

- **[official-companion]** [Perfect-Roadmap-To-Learn-Data-Science-In-2025 (Krish Naik)](https://github.com/krishnaik06/Perfect-Roadmap-To-Learn-Data-Science-In-2025) — Companion repo's Python module confirms OOP essentials belong before NumPy/pandas. (verification: `verified`, checked 2026-08-12)

## Labs

### Lab 1: Custom exceptions (concept)

- **Objective:** Extend the contact-book CLI from Week 3 to raise a custom `ContactNotFoundError` and handle it gracefully at the top level.
- **Dataset:** reuses Week 3's data
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 2h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** fit any scaler/encoder only on the training split before touching validation/test data

### Lab 2: Mini-project: refactor contact book to a class (applied)

- **Objective:** Rewrite the contact book as a `ContactBook` class with `add`, `find`, `delete` methods and a `__len__`; keep all Week 3 behavior working.
- **Dataset:** reuses Week 3's data
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 3h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** fit any scaler/encoder only on the training split before touching validation/test data


See `lab-01.ipynb` / `lab-02.py` in this folder for the starter files.

## Retrieval practice

5 questions in `quiz.md` — answer them from memory first, then check your
notes. Answers live in `quiz.md`'s answer section (kept separate so you can
self-test honestly).

## Common failure modes

- Catching a bare `except:` and silently swallowing real bugs.
- Forgetting `self` as the first parameter of an instance method.

## Deliverable

`ContactBook` class committed, passing the same manual test cases as Week 3's version, plus a cumulative quiz score in `quiz.md`.

## Definition of done

- Custom exception is raised and caught in at least one path
- `ContactBook` class replicates all Week 3 CLI behavior
- Cumulative quiz (Weeks 1-3 content) attempted and scored honestly
- Backlog: any unfinished Week 1-3 task is either done or explicitly `reduce-scope`d

## Stretch task (optional — never blocks advancing)

Add `__repr__` to `ContactBook` for a clean debug printout.

## This week's loop

1. **Plan** — re-read the outcomes and prerequisites above.
2. **Learn** — work through the resources; write `theory-notes.md` in your own words.
3. **Build** — `lab-01` (guided) then `lab-02` (partially blank).
4. **Test** — `quiz.md` retrieval questions + your lab's own tests/assertions.
5. **Explain** — fill in `templates/algorithm-card.md` for this week's core idea, if applicable.
6. **Reflect** — fill in `reflection.md`.
7. **Adapt** — record your advance / repeat / reduce-scope decision in `reflection.md`, then run:

```bash
python tools/update_progress.py --week 4 --status completed --confidence <1-5>
python tools/build_dashboard.py
```
