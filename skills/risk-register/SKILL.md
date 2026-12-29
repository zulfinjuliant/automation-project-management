---
name: risk-register
description: "Automation Project Management: List and export risks by score, or add and close risks, issues, assumptions and dependencies. Use when someone adds, updates or lists a risk or issue with probability and impact (daftar risiko, register risiko, urut skor, catat masalah). English or Indonesian."
---

# Risk register

List and export risks by score, or add and close RAID records. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/risk_register.py project.json --out out
python scripts/risk_register.py project.json --add risk --set "description=..." --set probability=3 --set impact=4 --set owner=PM --by "Name" --save project.json
```

`--add` also takes issue, assumption and dependency. Score is probability times impact. Scores are the team's judgement; do not invent them.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
