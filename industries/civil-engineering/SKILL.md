---
name: civil-engineering
description: "Automation Project Management for roads, bridges, drainage and structural engineering works: ready-made plans for infrastructure, roads, bridges, structural-engineering, industry KPIs, risks and compliance checklist. Use when a project mentions road, bridge, drainage, earthworks, infrastructure (jalan, jembatan, drainase, teknik sipil), even if nobody asks for a template. English or Indonesian."
---

# Civil engineering and infrastructure

Covers roads, bridges, drainage and structural engineering works. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/civil_engineering.py types
python scripts/civil_engineering.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/civil_engineering.py kpi --set earthwork_rate=NUMERATOR/DENOMINATOR
python scripts/civil_engineering.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/civil_engineering.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `infrastructure` | Infrastructure works | Pekerjaan infrastruktur |
| `roads` | Road project | Proyek jalan |
| `bridges` | Bridge project | Proyek jembatan |
| `structural-engineering` | Structural engineering | Rekayasa struktur |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Investigation: survey alignment and utilities; investigate soil
2. Design: design structures and pavement; approve design and land access
3. Works: earthworks and drainage; foundations and structures; utility relocation; pavement and road furniture
4. Acceptance: load test and as-built survey; provisional handover

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `earthwork_rate` | Earthwork productivity | cubic metres moved / machine hours | higher |
| `tests_passed` | Material tests passed | tests passed / tests done x 100 | higher |
| `ncr_closed` | Nonconformances closed | closed / raised x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (National design codes (SNI, Eurocode or AASHTO); ISO 45001 (occupational safety), and others). A qualified person must confirm which apply.
