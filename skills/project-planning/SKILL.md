---
name: project-planning
description: "Automation Project Management: Date the schedule, draft RACI rows and set the baseline after a named approval. Use when the plan needs dates, or the sponsor approves it (jadwalkan, tetapkan baseline, rencana disetujui). English or Indonesian."
---

# Project planning

Date the schedule, draft RACI rows and set the baseline after a named approval. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_planning.py project.json --out out
python scripts/project_planning.py project.json --baseline-approved-by "Name" --save project.json
```

Show the plan before asking for a baseline. Set a baseline only when a named person has approved it, and pass that name. `--baseline-draft` makes an unapproved draft. Re-baselining needs `--change-request` with an approved change.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
