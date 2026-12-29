---
name: six-sigma
description: "Automation Project Management: DPMO and sigma level from defect counts, Pp and Ppk from measurements. Use for defects, quality capability or sigma level (cacat produk, kapabilitas proses). English or Indonesian."
---

# Six Sigma

DPMO and sigma level from defect counts, Pp and Ppk from measurements. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/six_sigma.py --defects 27 --units 500 --opportunities 6
python scripts/six_sigma.py --csv measurements.csv --lsl 9.8 --usl 10.2
```

The sigma level includes the conventional 1.5 shift. Pp and Ppk use the overall standard deviation; they are not Cp and Cpk, which need rational subgroups. Check the data is stable and roughly normal before trusting either.

Do not invent facts, dates, costs or approvals. Reply in the user's language.
