---
name: resource-optimizer
description: "Automation Project Management: Load per resource, overallocation and delays within float that level it. Use when people or engineers are overallocated, overloaded, double booked or workload needs levelling (beban tim berlebih, perataan sumber daya). English or Indonesian."
---

# Resource optimizer

Load per resource, overallocation and delays within float that level it. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/resource_optimizer.py project.json --level --out out
python scripts/resource_optimizer.py project.json --level --save levelled.json
```

Levelling is a greedy suggestion, not an optimum, and never moves the finish date. Save to a new file unless the user accepts the moves.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
