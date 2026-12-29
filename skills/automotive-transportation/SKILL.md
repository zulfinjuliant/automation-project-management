---
name: automotive-transportation
description: "Automation Project Management for vehicle manufacturing, fleet management, railway, aviation and transport infrastructure: ready-made plans for vehicle-manufacturing, fleet-management, railway, aviation, transport-infrastructure, industry KPIs, risks and compliance checklist. Use when a project mentions vehicle, fleet, rail, airline, airport, transport (kendaraan, armada, kereta, penerbangan, transportasi), even if nobody asks for a template. English or Indonesian."
---

# Automotive and transportation

Covers vehicle manufacturing, fleet management, railway, aviation and transport infrastructure. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/automotive_transportation.py types
python scripts/automotive_transportation.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/automotive_transportation.py kpi --set fleet_availability=NUMERATOR/DENOMINATOR
python scripts/automotive_transportation.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/automotive_transportation.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `vehicle-manufacturing` | Vehicle manufacturing | Manufaktur kendaraan |
| `fleet-management` | Fleet management | Manajemen armada |
| `railway` | Railway project | Proyek perkeretaapian |
| `aviation` | Aviation project | Proyek penerbangan |
| `transport-infrastructure` | Transport infrastructure | Infrastruktur transportasi |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Requirements: define service and performance needs
2. Design and sourcing: design or specify vehicle and system; tender and contract supplier; safety case and certification plan
3. Build: build or deliver units; prepare depot and maintenance
4. Entry into service: type and acceptance tests; train crews and start service

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `fleet_availability` | Fleet availability | vehicle days available / vehicle days planned x 100 | higher |
| `on_time` | On-time performance | trips on time / trips operated x 100 | higher |
| `cost_per_km` | Cost per kilometre | operating cost / kilometres | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (IATF 16949 (automotive quality); ISO 26262 (vehicle functional safety), and others). A qualified person must confirm which apply.
