---
name: raci-matrix
description: "Automation Project Management: Draft missing RACI rows and export the matrix to CSV. Use when someone asks who is responsible, accountable, consulted or informed (matriks RACI, siapa penanggung jawab). English or Indonesian."
---

# RACI matrix

Draft missing RACI rows and export the matrix to CSV. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/raci_matrix.py project.json --out out
python scripts/raci_matrix.py project.json --save project.json
```

Drafts make the assignee Responsible, the project manager Accountable and the sponsor Informed. Each row needs exactly one Accountable. Confirm with the team.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
