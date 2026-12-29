---
name: risk-analyzer
description: "Automation Project Management: Rule-based delay, cost, vendor and resource warnings, escalations and the risk report. Use when someone asks what could go wrong, what to escalate, or wants early warnings (peringatan dini, eskalasi, potensi masalah). English or Indonesian."
---

# Risk analyzer

Rule-based delay, cost, vendor and resource warnings, escalations and the risk report. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/risk_analyzer.py project.json --out out
```

Warnings come from recorded data and fixed rules. They are not a statistical prediction; do not present them as probabilities.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
