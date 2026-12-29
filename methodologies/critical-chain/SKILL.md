---
name: critical-chain
description: "Automation Project Management: Size a project buffer and report how much of it is consumed. Use for critical chain, buffer management or fever chart questions (rantai kritis, penyangga proyek). English or Indonesian."
---

# Critical chain

Size a project buffer and report how much of it is used. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/critical_chain.py project.json --out out
```

Estimates are halved and half of the time removed from the chain becomes one project buffer. The chain is the critical path after levelling within float, so resource conflicts that need more than float are not resolved. Feeding buffers are not sized. Agree the method with the team before halving their estimates.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
