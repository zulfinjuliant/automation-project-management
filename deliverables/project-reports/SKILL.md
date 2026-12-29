---
name: project-reports
description: "Automation Project Management: The report pack for one audience (team, manager, steering committee), with a dashboard. Use before a review or steering meeting (paket laporan, rapat direksi, komite pengarah). English or Indonesian."
---

# Project reports

The report pack for one audience, with a dashboard. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_reports.py project.json --audience steering --format md,docx --out out
```

Audiences: team, management, steering, client. Read a client pack before it is sent: it holds cost and risk detail.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
