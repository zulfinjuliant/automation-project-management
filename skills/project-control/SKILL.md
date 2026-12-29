---
name: project-control
description: "Automation Project Management: Log a change request with its impact, move it through approval, or simulate a delay without changing anything. Use for scope changes, added work, change requests and what-if questions such as a delivery that slips (perubahan lingkup, tambah pekerjaan, simulasi keterlambatan). English or Indonesian."
---

# Project control

Log a change request with its impact, move it through approval, or simulate a delay without changing anything. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/project_control.py project.json --what-if 3.1:14
python scripts/project_control.py project.json --new "Added scope" --delay 3.1:5 --cost 2000 --by "Name" --save project.json
```

Only a named person approves or rejects. `--what-if` never changes the file. Without `--new`, `--id` or `--what-if` it lists the change requests.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
