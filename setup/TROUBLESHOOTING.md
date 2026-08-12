# Troubleshooting

## Low-RAM / low-disk mode (< 8 GB RAM or < 5 GB free disk)

- Install only `pip install -e ".[dev]"` plus `numpy pandas scikit-learn matplotlib` by hand
  instead of the full `core` extra; skip `statsmodels`/`seaborn` until Phase 2's stats weeks.
- Use small dataset variants: every lab lists a "tiny synthetic fallback" —
  use it instead of the full download.
- In Phase 4 (deep learning), train on a subset (e.g. 2,000 images instead
  of the full dataset) and reduce epochs — the lab's success criteria scale
  with dataset size, not a fixed accuracy target.
- Prefer Google Colab or Kaggle Notebooks for Phase 4-5 labs if local RAM is
  the bottleneck; both give you a fresh machine per session, free.
- Close JupyterLab kernels you're not using — each one holds its own memory.

## Common setup errors

**`python: command not found` (macOS/Linux)**
Use `python3` instead, or `alias python=python3` in your shell profile.

**`uv: command not found`**
Skip to the `venv`+`pip` path in setup/INSTALL.md — nothing else in this
pack depends on uv specifically.

**`pip install torch` is very slow or huge**
You don't need it until Phase 4 (Week 25). Skip it earlier.

**PowerShell blocks `Activate.ps1` ("running scripts is disabled")**
Run once, in an admin PowerShell:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**Jupyter kernel doesn't see installed packages**
Make sure the venv is activated *before* you launch `jupyter lab`, or
register the kernel explicitly:
```bash
python -m ipykernel install --user --name ai-ml-pack
```

**`python tools/validate_pack.py` fails on a fresh clone**
Run `pip install -e .` first (it needs `pyyaml` and `jsonschema` from the
base dependencies, not an extra).

**GPU not detected in PyTorch**
Expected on CPU-only machines — every lab in this pack is designed to run
on CPU, just slower. Use Colab/Kaggle free GPU sessions if you want speed.

**Windows path length errors when cloning**
Enable long paths once, in an admin PowerShell:
```powershell
git config --system core.longpaths true
```

## Generator tool errors

**`generate_week.py` says a file already exists and refuses to overwrite**
This is intentional — it protects your notes/labs. Pass `--force` only if
you're sure; it still writes a timestamped `.bak.<timestamp>` copy first.

**`update_progress.py` rejects my status/confidence value**
Statuses are restricted to the fixed set in `progress/README.md`; confidence
must be an integer 1-5. Check `python tools/update_progress.py --help`.

**Dashboard numbers look stale after editing `curriculum.yaml`**
Re-run `python tools/build_dashboard.py` — it isn't watched automatically.

Still stuck? Open a GitHub Issue using the "Blocker" template in
`.github/ISSUE_TEMPLATE/blocker.md`.
