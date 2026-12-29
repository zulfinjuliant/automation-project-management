---
name: lean
description: "Automation Project Management: Flow efficiency, bottleneck and takt time from a value stream CSV. Use for waste, bottleneck or value stream questions (pemborosan, hambatan aliran). English or Indonesian."
---

# Lean

Flow efficiency, bottleneck and takt time from a value stream. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/lean.py --csv value-stream.csv --available 480 --demand 40
```

Columns `step,process_time,wait_time` in one time unit, measured at the workplace. Flow efficiency is process time divided by lead time. Attack the longest wait first, then steps over takt.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
