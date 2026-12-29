---
name: architecture-interior
description: "Automation Project Management for architectural design, interior projects, renovation and space planning: ready-made plans for architectural-design, interior-fit-out, renovation, space-planning, industry KPIs, risks and compliance checklist. Use when a project mentions design studio, office fit-out, home renovation, layout (arsitek, interior, renovasi, tata ruang), even if nobody asks for a template. English or Indonesian."
---

# Architecture and interior design

Covers architectural design, interior projects, renovation and space planning. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/architecture_interior.py types
python scripts/architecture_interior.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/architecture_interior.py kpi --set design_revisions=NUMERATOR/DENOMINATOR
python scripts/architecture_interior.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/architecture_interior.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `architectural-design` | Architectural design | Desain arsitektur |
| `interior-fit-out` | Interior fit-out | Proyek interior |
| `renovation` | Renovation | Renovasi |
| `space-planning` | Space planning | Perencanaan ruang |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Brief: capture client brief and site measure
2. Concept: develop space plan and concept; material and furniture boards; client approves concept
3. Documentation: draw construction documents; specify finishes and schedules
4. Delivery: build and supervise; snag and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `design_revisions` | Revisions per deliverable | revision rounds / deliverables | lower |
| `space_efficiency` | Usable area ratio | usable area m2 / gross area m2 x 100 | higher |
| `cost_per_m2` | Cost per square metre | total cost / gross area m2 | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Local building and fire code; Accessibility standards, and others). A qualified person must confirm which apply.
