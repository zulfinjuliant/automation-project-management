---
name: project-monitoring
description: "Automation Project Management: Run the whole cycle: validate, forecast, compare with the last run, list actions per owner, draft messages, build reports, Gantt and dashboard. Use for the daily, weekly or monthly project update, follow-ups and owner reminders (pantau proyek, rutin mingguan, ingatkan penanggung jawab). English or Indonesian."
---

# Project monitoring

Run the whole cycle: validate, forecast, compare with the last run, list actions per owner, draft messages, build reports, Gantt and dashboard. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_monitoring.py project.json --out out --as-of today --cadence weekly --fail-on red
```

Keep the same `--out` folder so each run is compared with the previous one. Present health with reasons, changes, decisions needed, then actions per owner. Messages in `out/notifications/` are drafts; a person sends them. For scheduled runs see `references/automation.md` in the `automation-project-management` skill.

Add `--lang id` for an Indonesian summary and drafts. KPI figures stored by the industry `kpi` command appear in the summary.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
