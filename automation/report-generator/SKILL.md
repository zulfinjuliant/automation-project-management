---
name: report-generator
description: "Automation Project Management: Any report type in Markdown, Word DOCX, PDF, Excel, CSV or JSON. Use when someone wants to export or write a weekly, monthly or status report (laporan mingguan, bulanan, status). English or Indonesian."
---

# Report generator

Any report type in Markdown, DOCX, PDF, Excel, CSV or JSON. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/report_generator.py project.json --report weekly,risk --format md,docx --out out
```

Types include charter, pmp, daily, weekly, monthly, executive, status, risk, financial, schedule, resource, health, steering, closure, lessons and quality; `--report all` builds every one. Indonesian with `--lang id`.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
