---
name: management-consulting
description: "Automation Project Management for business transformation, restructuring and strategic consulting engagements: ready-made plans for business-transformation, organizational-restructuring, strategic-consulting, industry KPIs, risks and compliance checklist. Use when a project mentions client engagement, transformation, operating model, reorganisation (konsultan, transformasi, restrukturisasi organisasi), even if nobody asks for a template. English or Indonesian."
---

# Management consulting

Covers business transformation, restructuring and strategic consulting engagements. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/management_consulting.py types
python scripts/management_consulting.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/management_consulting.py kpi --set utilisation=NUMERATOR/DENOMINATOR
python scripts/management_consulting.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/management_consulting.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `business-transformation` | Business transformation | Transformasi bisnis |
| `organizational-restructuring` | Organizational restructuring | Restrukturisasi organisasi |
| `strategic-consulting` | Strategic consulting engagement | Konsultasi strategis |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Mobilisation: agree scope and engagement letter
2. Assessment: interview stakeholders; analyse data and benchmarks
3. Design: design target operating model; assess change impact; steering committee decision
4. Transition: implement priority changes; hand over and close

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `utilisation` | Consultant utilisation | billable hours / available hours x 100 | higher |
| `realisation` | Fee realisation | fees billed / fees at standard rate x 100 | higher |
| `recommendations_adopted` | Recommendations adopted | adopted / presented x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 20700 (management consultancy services); Labour rules that apply to restructuring, and others). A qualified person must confirm which apply.
