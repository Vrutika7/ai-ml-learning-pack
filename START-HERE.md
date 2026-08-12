# Start Here

Five steps, about 20 minutes, and you're into Week 1.

## 1. Install

```bash
python -m venv .venv
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```
**macOS/Linux**
```bash
source .venv/bin/activate
```

```bash
python -m pip install --upgrade pip
pip install -e ".[core,dev]"
```

Stuck? See [setup/INSTALL.md](setup/INSTALL.md) or
[setup/TROUBLESHOOTING.md](setup/TROUBLESHOOTING.md).

## 2. Check the pack is healthy

```bash
python tools/validate_pack.py
pytest -q
```

Both should report success. If not, fix the reported issue before
continuing — the generator and dashboard both depend on `curriculum.yaml`
being well-formed.

## 3. Open Week 1

```bash
cd weeks/week-01
```

Read `README.md` there first — it has this week's outcomes, resources,
labs, and Definition of Done. It's already materialized; you don't need to
run the generator for Weeks 1-4.

## 4. Start the loop

Follow the seven-step loop described in the main [README.md](README.md):
Plan -> Learn -> Build -> Test -> Explain -> Reflect -> Adapt. Log time and
confidence as you go:

```bash
python tools/update_progress.py --week 1 --status in-progress --hours 1.0
```

## 5. When you finish Week 1

```bash
python tools/update_progress.py --week 1 --status completed --confidence 4
python tools/build_dashboard.py
python tools/generate_week.py --week 5
```

(Weeks 1-4 are already materialized; from Week 5 onward, `generate_week.py`
builds the folder from `curriculum.yaml` the first time you reach it.)

Suggested Git rhythm — see [progress/README.md](progress/README.md) for
the full model:

```bash
git checkout -b week/01-orientation
git add weeks/week-01 progress/
git commit -m "Week 1: orientation and tools - complete"
```

## What if I already know some of this?

Edit `learner-profile.yaml` and mark the relevant weeks
`skipped-with-reason` via:

```bash
python tools/update_progress.py --week 3 --status skipped-with-reason
```

Then jump ahead. The generator and dashboard both handle skipped weeks
correctly — nothing forces you through material you've already mastered.

## Next three things to do right now

1. Run the install + validate commands above.
2. Open `weeks/week-01/README.md` and do today's Plan + Learn steps.
3. Skim [ROADMAP.md](ROADMAP.md) once so you know where Week 1 is headed.
