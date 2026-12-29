---
name: cpm
description: "Automation Project Management: Critical path, float and near-critical activities, planned or forecast. Use when someone asks for the critical path, slack or which tasks move the finish date (jalur kritis, kelonggaran). English or Indonesian."
---

# Critical path method

Critical and near-critical activities, planned or forecast. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/cpm.py project.json --forecast --near 3
```

Do not name a critical path when the script reports an incomplete network. The calculation ignores resource limits; see `resource-optimizer`.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
