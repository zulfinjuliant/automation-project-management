---
name: pmbok
description: "Automation Project Management: Show which of the ten PMBOK knowledge areas have data in a project. Use when someone asks about PMBOK coverage or which knowledge areas are empty (area pengetahuan). English or Indonesian."
---

# PMBOK

Show which of the ten PMBOK knowledge areas have data in a project. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/pmbok.py project.json --out out
```

Areas: integration, scope, schedule, cost, quality, resource, communications, risk, procurement, stakeholder. A `yes` means data exists, not that it is good. Use the gaps as questions for the project manager.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
