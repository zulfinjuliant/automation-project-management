---
name: schedule-optimizer
description: "Automation Project Management: Rank ways to finish earlier by shortening (crash) or overlapping (fast track) critical activities. Use when the deadline is missed or must move earlier (percepat jadwal, selesai lebih awal, kejar target), even without naming a technique. English or Indonesian."
---

# Schedule optimizer

Rank ways to finish earlier by shortening or overlapping critical activities. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/schedule_optimizer.py project.json --target 2027-06-30 --max-cut 0.25 --out out
```

Each option is simulated alone and the file is never changed. Savings do not simply add up. Crashing needs resource or money and fast-tracking raises rework risk; say so when presenting.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
