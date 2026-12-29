---
name: electrical-engineering
description: "Automation Project Management for electrical installation, power distribution and electrical infrastructure: ready-made plans for electrical-installation, power-distribution, electrical-infrastructure, industry KPIs, risks and compliance checklist. Use when a project mentions substation, switchgear, transformer, cabling, power network (listrik, gardu, trafo, distribusi daya), even if nobody asks for a template. English or Indonesian."
---

# Electrical engineering

Covers electrical installation, power distribution and electrical infrastructure. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/electrical_engineering.py types
python scripts/electrical_engineering.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/electrical_engineering.py kpi --set load_factor=NUMERATOR/DENOMINATOR
python scripts/electrical_engineering.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/electrical_engineering.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `electrical-installation` | Electrical installation | Instalasi listrik |
| `power-distribution` | Power distribution | Distribusi daya |
| `electrical-infrastructure` | Electrical infrastructure | Infrastruktur kelistrikan |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Design: calculate load and fault levels; design single line and protection
2. Procurement: order switchgear and transformer
3. Installation: lay cable routes and earthing; mount and terminate panels
4. Energisation: test insulation and protection; energise and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `load_factor` | Load factor | average load kW / peak load kW x 100 | higher |
| `losses` | Distribution losses | energy lost kWh / energy supplied kWh x 100 | lower |
| `tests_first_pass` | Tests passed first time | passed first time / circuits tested x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (IEC 60364 or PUIL (low voltage installations); NFPA 70E (electrical safety at work), and others). A qualified person must confirm which apply.
