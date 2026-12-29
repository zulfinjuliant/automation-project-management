---
name: project-planner
description: "Automation Project Management: Create a new project file from an industry template, a CSV task list or an indented outline. Use when someone wants to start, set up or draft a new project plan or import tasks (buat proyek baru, rencana awal, impor daftar pekerjaan). English or Indonesian."
---

# Project planner

Create a project file from an industry template, a CSV task list or an indented outline. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_planner.py --list
python scripts/project_planner.py --industry construction --type building-construction --id P-001 --name "Name" --start 2027-01-04 --save project.json
python scripts/project_planner.py --outline wbs.txt --id P-001 --name "Name" --start 2027-01-04 --save project.json
```

An outline line reads `name | working days | owner | predecessors`; indented lines make a phase. Never overwrites an existing project file. Template durations are placeholders.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
