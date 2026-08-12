# Week 1 — Orientation: how AI/ML/DL/GenAI/DS fit together

Phase 0: Orientation and tools 

**Prerequisites:** None — this is Week 1
**Playlist label:** n/a (not a Phase 3 week)
**Hours:** 6 min / 10 standard / 15 stretch

## Outcomes

By the end of this week you can:

- Explain in your own words how AI, ML, deep learning, generative AI, and data science relate as nested/overlapping fields
- Navigate your OS terminal: change directories, list files, create/move/delete files and folders
- Install and open VS Code, and run a Python file from its integrated terminal
- Explain why this pack tracks progress with Git commits and a machine-readable ledger instead of just checkboxes

## Theory hint

AI is the umbrella goal (build systems that act intelligently); ML is one strategy for getting there (learn patterns from data instead of hand-coding rules); deep learning is a family of ML models (neural networks) good at unstructured data; generative AI is a class of models that produce new content; data science is the broader practice of extracting insight from data, using ML as one of its tools.

## Resources

- **[official-companion]** [Complete-RoadMap-To-Learn-AI (Krish Naik)](https://github.com/krishnaik06/Complete-RoadMap-To-Learn-AI) — Skim the roadmap's overview before diving into any single phase. (verification: `verified`, checked 2026-08-12)
- **[supplementary]** [Python.org — Setting up Python](https://www.python.org/about/gettingstarted/) — Official beginner setup guide. (verification: `verified`, checked 2026-08-12)

## Labs

### Lab 1: Terminal scavenger hunt (concept)

- **Objective:** Use only the terminal to create a folder tree, write a text file into it, move it, and delete a decoy file.
- **Dataset:** none — filesystem only
- **Prerequisites:** this week's theory hint and prior week's deliverable
- **Time estimate:** 2h
- **From-scratch:** no
- **Success criteria:** meets the objective stated above, verified by the lab's own assertions/tests
- **Reproducible seed required:** yes
- **Leakage check:** not applicable — this lab has no train/validation/test split

### Lab 2: Hello, environment (applied)

- **Objective:** Install VS Code + Python, write and run a script that prints your Python version and current working directory.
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

- Confusing 'AI' as marketing term with ML as a technical method — keep the two questions ('what does it do' vs 'how does it work') separate.
- Running scripts from the wrong working directory and getting file-not-found errors.

## Deliverable

A committed `week-01/reflection.md` plus a screenshot-free terminal transcript (as a `.txt` or fenced code block) of the scavenger hunt.

## Definition of done

- You can state the AI/ML/DL/GenAI/DS relationship without notes
- You can create/move/delete files and change directories from the terminal unaided
- `python --version` and a one-line script run successfully from VS Code's terminal
- Week 1 deliverable is committed to Git

## Stretch task (optional — never blocks advancing)

Try one keyboard-shortcut-only VS Code workflow (no mouse) for 10 minutes.

## This week's loop

1. **Plan** — re-read the outcomes and prerequisites above.
2. **Learn** — work through the resources; write `theory-notes.md` in your own words.
3. **Build** — `lab-01` (guided) then `lab-02` (partially blank).
4. **Test** — `quiz.md` retrieval questions + your lab's own tests/assertions.
5. **Explain** — fill in `templates/algorithm-card.md` for this week's core idea, if applicable.
6. **Reflect** — fill in `reflection.md`.
7. **Adapt** — record your advance / repeat / reduce-scope decision in `reflection.md`, then run:

```bash
python tools/update_progress.py --week 1 --status completed --confidence <1-5>
python tools/build_dashboard.py
```
