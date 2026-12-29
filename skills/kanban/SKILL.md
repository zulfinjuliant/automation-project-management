---
name: kanban
description: "Automation Project Management: Work in progress per owner against a limit, cycle time and throughput. Use for kanban, WIP limits, too many open tasks or cycle time (pekerjaan menumpuk, batas WIP). English or Indonesian."
---

# Kanban

Work in progress per owner against a limit, cycle time and throughput. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/kanban.py project.json --wip-limit 3
```

Cycle time and throughput come from `actual_start` and `actual_finish`; without them they are not available. Exit code 1 means an owner is over the limit: help finish work before starting more.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
