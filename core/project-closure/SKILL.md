---
name: project-closure
description: "Automation Project Management: Check closure readiness and write the closure and lessons learned reports. Use when work is finished or ending, for handover, sign-off or lessons learned (penutupan proyek, serah terima, pelajaran yang didapat). English or Indonesian."
---

# Project closure

Check closure readiness and write the closure and lessons learned reports. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_closure.py project.json --out out
```

Exit code 1 means work is still incomplete. Closing the project and accepting deliverables are decisions for a named person.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
