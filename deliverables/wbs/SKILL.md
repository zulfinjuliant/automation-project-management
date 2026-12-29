---
name: wbs
description: "Automation Project Management: Export the work breakdown structure to Excel and CSV, or build it from an indented outline. Use when someone wants a WBS or to break work into packages (struktur rincian kerja, uraikan pekerjaan). English or Indonesian."
---

# Work breakdown structure

Export the WBS to Excel and CSV, or build it from an outline. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/wbs.py project.json --out out
python scripts/wbs.py project.json --outline wbs.txt --replace --save project.json
```

A WBS with an approved baseline is not replaced; raise a change request instead.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
