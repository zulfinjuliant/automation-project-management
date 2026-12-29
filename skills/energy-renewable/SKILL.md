---
name: energy-renewable
description: "Automation Project Management for solar, wind, hydro, geothermal and power generation projects: ready-made plans for solar, wind, hydroelectric, geothermal, power-generation, industry KPIs, risks and compliance checklist. Use when a project mentions solar PV, wind farm, hydro, geothermal, power plant (PLTS, PLTB, PLTA, PLTP, pembangkit), even if nobody asks for a template. English or Indonesian."
---

# Energy and renewable energy

Covers solar, wind, hydro, geothermal and power generation projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/energy_renewable.py types
python scripts/energy_renewable.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/energy_renewable.py kpi --set capacity_factor=NUMERATOR/DENOMINATOR
python scripts/energy_renewable.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/energy_renewable.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `solar` | Solar power plant | PLTS |
| `wind` | Wind farm | PLTB |
| `hydroelectric` | Hydroelectric plant | PLTA |
| `geothermal` | Geothermal plant | PLTP |
| `power-generation` | Power generation plant | Pembangkit listrik |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Development: resource and yield study; land, permits and grid application; power purchase and financial close
2. Engineering: detailed design; order main equipment
3. Construction: civil and mounting works; install generation equipment
4. Commissioning: grid compliance tests; commercial operation and handover

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `capacity_factor` | Capacity factor | energy generated MWh / capacity MW times hours x 100 | higher |
| `performance_ratio` | Performance ratio | actual yield / expected yield x 100 | higher |
| `cost_per_mw` | Cost per installed MW | total cost / installed MW | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Grid code of the system operator; IEC 61724 (photovoltaic performance), and others). A qualified person must confirm which apply.
