---
name: progress-analyzer
description: "Automation Project Management: What is behind schedule or plan, blocked, slipping or about to start. Use when someone asks what is late, stuck, at risk this week or starting soon (pekerjaan telat, tertinggal, terhambat, minggu ini). English or Indonesian."
---

# Progress analyzer

What is behind plan, blocked, slipping or about to start. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/progress_analyzer.py project.json --out out
```

Behind plan means 15 or more points under the share of time elapsed. The file is not changed; record updates with `project-execution`.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
