---
name: business-management
description: "Automation Project Management for business strategy, operations, development and corporate planning: ready-made plans for business-strategy, business-operations, business-development, corporate-planning, industry KPIs, risks and compliance checklist. Use when a project mentions annual plan, strategy, new market, operations improvement (strategi bisnis, pengembangan usaha, rencana korporat), even if nobody asks for a template. English or Indonesian."
---

# Business management

Covers business strategy, operations, development and corporate planning. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/business_management.py types
python scripts/business_management.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/business_management.py kpi --set revenue_target=NUMERATOR/DENOMINATOR
python scripts/business_management.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/business_management.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `business-strategy` | Business strategy | Strategi bisnis |
| `business-operations` | Business operations | Operasional bisnis |
| `business-development` | Business development | Pengembangan bisnis |
| `corporate-planning` | Corporate planning | Perencanaan korporat |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Diagnosis: analyse market and internal position; collect financial baseline
2. Strategy: set objectives and options; approve business case
3. Rollout: redesign priority processes; set budget and targets; launch initiatives
4. Review: review results against targets

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `revenue_target` | Revenue against target | actual revenue / target revenue x 100 | higher |
| `operating_margin` | Operating margin | operating profit / revenue x 100 | higher |
| `initiatives_on_track` | Initiatives on track | initiatives on track / all initiatives x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 56002 (innovation management); Company governance and delegation of authority, and others). A qualified person must confirm which apply.
