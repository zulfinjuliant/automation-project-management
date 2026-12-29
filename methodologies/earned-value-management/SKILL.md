---
name: earned-value-management
description: "Automation Project Management: BAC, PV, EV, AC, variances, CPI, SPI, TCPI and three EAC forecasts. Use when someone asks for earned value, performance index or estimate at completion (nilai hasil, kinerja biaya dan jadwal). English or Indonesian."
---

# Earned value management

BAC, PV, EV, AC, variances, CPI, SPI, TCPI and three EAC forecasts. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/earned_value_management.py project.json --out out
```

Needs budgets, a baseline and a status date. Report `not available` as it is. EAC is a forecast, not spend. CPI and SPI below 1 mean over cost and behind schedule.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
