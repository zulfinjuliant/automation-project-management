---
name: prince2
description: "Automation Project Management: Manage by exception: compare each stage with time and cost tolerances. Use for PRINCE2, stage tolerances or exception reporting (toleransi tahap, laporan pengecualian). English or Indonesian."
---

# PRINCE2

Manage by exception: compare each stage with time and cost tolerances. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/prince2.py project.json --time-tolerance 5 --cost-tolerance 10 --out out
```

Stages are the level 1 phases. An exception (exit code 1) goes to the project board with options; the project manager does not absorb it. Agree tolerances with the board first. Needs a baseline.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
