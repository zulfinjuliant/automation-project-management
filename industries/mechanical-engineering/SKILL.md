---
name: mechanical-engineering
description: "Automation Project Management for machinery, mechanical systems, equipment installation and maintenance projects: ready-made plans for machinery, mechanical-systems, equipment-installation, maintenance, industry KPIs, risks and compliance checklist. Use when a project mentions pump, compressor, HVAC, boiler, overhaul, shutdown (mesin, mekanikal, pemasangan peralatan, pemeliharaan), even if nobody asks for a template. English or Indonesian."
---

# Mechanical engineering

Covers machinery, mechanical systems, equipment installation and maintenance projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/mechanical_engineering.py types
python scripts/mechanical_engineering.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/mechanical_engineering.py kpi --set availability=NUMERATOR/DENOMINATOR
python scripts/mechanical_engineering.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/mechanical_engineering.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `machinery` | Machinery project | Proyek permesinan |
| `mechanical-systems` | Mechanical systems | Sistem mekanikal |
| `equipment-installation` | Equipment installation | Instalasi peralatan |
| `maintenance` | Maintenance shutdown | Proyek pemeliharaan |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Engineering: define load and performance requirements; design and select equipment
2. Procurement: order equipment and spares; factory acceptance test
3. Installation: prepare foundations and utilities; install and align machine
4. Commissioning: run tests under load; train operators and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `availability` | Equipment availability | uptime hours / planned hours x 100 | higher |
| `mtbf` | Mean time between failures | operating hours / failures | higher |
| `mttr` | Mean time to repair | repair hours / repairs | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ASME codes where pressure or lifting equipment applies; ISO 12100 (machine safety), and others). A qualified person must confirm which apply.
