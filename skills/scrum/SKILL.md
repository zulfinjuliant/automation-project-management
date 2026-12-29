---
name: scrum
description: "Automation Project Management: Draft the next sprint from an ordered backlog and recent velocity. Use for sprint planning or choosing what fits the next sprint (rencana sprint berikutnya). English or Indonesian."
---

# Scrum

Draft the next sprint from an ordered backlog and recent velocity. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/scrum.py --csv backlog.csv --capacity 20
```

Rows are in priority order. Items that are Done or not estimated are left out. The team decides what it commits to; present the result as a proposal. Without `--capacity` the recent velocity is used.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
