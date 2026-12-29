---
name: project-initiation
description: "Automation Project Management: Check how ready a project is to start and list what the charter still lacks. Use at kick off, when asked whether a project is ready to start or approve (mulai proyek, kesiapan, kick off). English or Indonesian."
---

# Project initiation

Check how ready a project is to start and produce its charter. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_initiation.py project.json --out out --format md,docx
```

Report the completeness score, what is missing and every error. The score measures completeness, not quality. Ask for missing objectives, scope, sponsor and approval path; do not write them yourself. Exit code 1 means the file has errors.

To record what the sponsor or manager said, add `--set KEY=VALUE` (repeatable: sponsor, manager, end_date, objectives, scope, out_of_scope, constraints, success_criteria) with `--by NAME --save project.json`.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
