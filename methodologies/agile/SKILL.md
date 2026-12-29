---
name: agile
description: "Automation Project Management: Velocity, burndown and sprints left, from a backlog CSV. Use when someone asks about velocity, burndown or how long the backlog will take (kecepatan tim, sisa sprint). English or Indonesian."
---

# Agile

Velocity, burndown and sprints left, from a backlog. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/agile.py --csv backlog.csv
```

Columns `id,points,sprint,status`; a project file with `backlog` and `sprints` also works. A sprint counts as closed when all its items are Done. Velocity is the mean of the last three closed sprints and is not a promise. Do not compare velocity between teams.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
