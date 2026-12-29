---
name: budget-plan
description: "Automation Project Management: Monthly time-phased budget with cumulative totals. Use when someone asks how much money is needed per month, cash flow or cumulative spend (rencana anggaran bulanan, arus kas). English or Indonesian."
---

# Budget plan

Monthly time-phased budget with cumulative totals. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/budget_plan.py project.json --out out
```

Each task budget is spread evenly over its baseline working days. Contingency is shown apart. Tasks without a budget are not included.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
