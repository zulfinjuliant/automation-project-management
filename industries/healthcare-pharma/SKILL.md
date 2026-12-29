---
name: healthcare-pharma
description: "Automation Project Management for hospital development, pharmaceutical production, clinical operations and medical research: ready-made plans for hospital-development, pharmaceutical-production, clinical-operations, medical-research, industry KPIs, risks and compliance checklist. Use when a project mentions hospital, clinic, drug manufacturing, GMP, clinical trial (rumah sakit, klinik, farmasi, riset medis), even if nobody asks for a template. English or Indonesian."
---

# Healthcare and pharmaceuticals

Covers hospital development, pharmaceutical production, clinical operations and medical research. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/healthcare_pharma.py types
python scripts/healthcare_pharma.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/healthcare_pharma.py kpi --set deviation_closed=NUMERATOR/DENOMINATOR
python scripts/healthcare_pharma.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/healthcare_pharma.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `hospital-development` | Hospital development | Pengembangan rumah sakit |
| `pharmaceutical-production` | Pharmaceutical production | Produksi farmasi |
| `clinical-operations` | Clinical operations | Operasional klinis |
| `medical-research` | Medical research | Riset medis |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Planning: write protocol or service plan; map regulatory pathway
2. Approval: ethics and authority submission
3. Readiness: qualify facility and equipment; train and authorise staff; set up data capture
4. Operation: run study, batch or service; quality review and release

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `deviation_closed` | Deviations closed on time | closed on time / due x 100 | higher |
| `enrolment` | Enrolment against target | subjects enrolled / subjects planned x 100 | higher |
| `right_first_time` | Batches right first time | batches without deviation / batches made x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ICH E6 Good Clinical Practice; GMP (CPOB) for production, and others). A qualified person must confirm which apply.
