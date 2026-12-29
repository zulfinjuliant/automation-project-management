---
name: waterfall
description: "Automation Project Management: Phase gate status, and work that started before the previous phase finished. Use for phase gates, sequential delivery or skipped phases (gerbang fase, fase terlewati). English or Indonesian."
---

# Waterfall

Phase gate status, and work that started before the previous phase finished. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/waterfall.py project.json
```

A phase gate passes when every activity in it is complete. Exit code 1 lists early starts: either the gate was waived by someone with authority, or the work is at risk of rework.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
