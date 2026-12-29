---
name: construction
description: "Automation Project Management for building construction from design freeze to handover: ready-made plans for building-construction, industry KPIs, risks and compliance checklist. Use when a project mentions office building, house, tower, contractor, handover (konstruksi gedung, kontraktor, pembangunan), even if nobody asks for a template. English or Indonesian."
---

# Building construction

Covers building construction from design freeze to handover. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/construction.py types
python scripts/construction.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/construction.py kpi --set plan_complete=NUMERATOR/DENOMINATOR
python scripts/construction.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/construction.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `building-construction` | Building construction | Konstruksi gedung |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Preconstruction: finalise drawings and permits; tender long lead materials; mobilise site
2. Substructure: excavate and place foundations; inspect foundations
3. Superstructure: erect frame and slabs; build envelope and roof
4. Fit-out: install mechanical and electrical; interior finishes
5. Handover: test, snag and commission; final inspection and handover

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `plan_complete` | Percent plan complete | tasks completed / tasks planned x 100 | higher |
| `rework` | Rework rate | rework hours / total hours x 100 | lower |
| `trir` | Recordable incident rate | recordable incidents / hours worked x 200000 | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 45001 (occupational safety); Local building code and permits, and others). A qualified person must confirm which apply.
