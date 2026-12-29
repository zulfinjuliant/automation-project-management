---
name: project-execution
description: "Automation Project Management: Record actual progress and cost, one task or a whole CSV from the team. Use when someone reports percent done, actual dates or actual cost (update progres, catat realisasi, biaya aktual). English or Indonesian."
---

# Project execution

Record actual progress and cost, one task or a whole CSV from the team. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_execution.py project.json --task 2.1 --percent 60 --date 2027-02-12 --by "Name" --save project.json
python scripts/project_execution.py project.json --csv progress-updates.csv --save project.json
```

Record only what the user or an owner reported. A CSV applies completely or not at all. Keep `actual_cost` empty when unknown.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
