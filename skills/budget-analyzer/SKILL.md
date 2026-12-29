---
name: budget-analyzer
description: "Automation Project Management: Cost by phase, the largest overruns and whether contingency covers the forecast. Use when someone asks about spending, cost overrun, over budget, money left or contingency (biaya membengkak, boros, anggaran terlampaui), even without saying budget analysis. English or Indonesian."
---

# Budget analyzer

Cost by phase, the largest overruns and whether contingency covers the forecast. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/budget_analyzer.py project.json --out out
```

Exit code 1 means the forecast overrun is larger than the contingency. Releasing contingency is a decision for a named person.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
