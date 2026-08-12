# Week 2 — Python, Jupyter, Git/GitHub, and a reproducible first script

Phase 0: Orientation and tools  — **Phase gate**

**Prerequisites:** Week 1 deliverable and Definition of Done
**Playlist label:** n/a (not a Phase 3 week)
**Hours:** 6 min / 10 standard / 15 stretch

## Outcomes

By the end of this week you can:

- Install Python 3.11+, create and activate a virtual environment
- Install and launch JupyterLab, and run a notebook cell
- Initialize a Git repository, make commits, and push to a GitHub remote
- Explain why a virtual environment prevents 'works on my machine' dependency conflicts
- Write and run a first reproducible notebook/script with a fixed random seed

## Theory hint

A virtual environment is an isolated folder of installed packages tied to one project, so upgrading a package for Project B never silently breaks Project A. Git tracks every saved snapshot of your code; GitHub hosts that history so you (and others) can see, review, and recover it.

## Resources

- **[official-companion]** [Perfect-Roadmap-To-Learn-Data-Science-In-2025 (Krish Naik)](https://github.com/krishnaik06/Perfect-Roadmap-To-Learn-Data-Science-In-2025) — This repo's Python-first ordering is what Phase 1 follows. (verification: `verified`, checked 2026-08-12)
- **[supplementary]** [Git — Official Book, Ch. 1-2](https://git-scm.com/book/en/v2) — Free, canonical Git reference. (verification: `verified`, checked 2026-08-12)

## Labs

### Lab 1: Environment and notebook setup (concept)

- **Objective:** Create a venv, install jupyterlab, open a notebook, and run a cell that imports sys and prints sys.version.
- **Dataset:** none
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 2h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** not applicable — this lab has no train/validation/test split

### Lab 2: First reproducible script + Git history (applied)

- **Objective:** Write a script that sets `random.seed(42)`, generates 10 random numbers, and prints their mean; commit it with two incremental commits.
- **Dataset:** none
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

- Committing the `.venv` folder itself (huge, machine-specific) instead of ignoring it.
- Forgetting to activate the virtual environment before installing packages, polluting the global Python install.

## Deliverable

A GitHub repo (can be private) with at least 2 commits and a `.gitignore` covering `.venv/`.

## Definition of done

- `python -m venv` and activation both work on your machine
- A Jupyter notebook cell runs successfully
- `git log` shows 2+ meaningful commits
- You can explain venvs and Git commits to someone else in your own words

## Stretch task (optional — never blocks advancing)

Push your repo to GitHub and enable the built-in README preview.

## This week's loop

1. **Plan** — re-read the outcomes and prerequisites above.
2. **Learn** — work through the resources; write `theory-notes.md` in your own words.
3. **Build** — `lab-01` (guided) then `lab-02` (partially blank).
4. **Test** — `quiz.md` retrieval questions + your lab's own tests/assertions.
5. **Explain** — fill in `templates/algorithm-card.md` for this week's core idea, if applicable.
6. **Reflect** — fill in `reflection.md`.
7. **Adapt** — record your advance / repeat / reduce-scope decision in `reflection.md`, then run:

```bash
python tools/update_progress.py --week 2 --status completed --confidence <1-5>
python tools/build_dashboard.py
```
