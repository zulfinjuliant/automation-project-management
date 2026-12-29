---
name: manufacturing
description: "Automation Project Management for production planning, factory expansion, industrial automation and lean manufacturing: ready-made plans for production-planning, factory-expansion, industrial-automation, lean-manufacturing, industry KPIs, risks and compliance checklist. Use when a project mentions plant, production line, capacity, automation cell, lean (pabrik, lini produksi, manufaktur, otomasi industri), even if nobody asks for a template. English or Indonesian."
---

# Manufacturing and industrial engineering

Covers production planning, factory expansion, industrial automation and lean manufacturing. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/manufacturing.py types
python scripts/manufacturing.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/manufacturing.py kpi --set oee=NUMERATOR/DENOMINATOR
python scripts/manufacturing.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/manufacturing.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `production-planning` | Production planning | Perencanaan produksi |
| `factory-expansion` | Factory expansion | Perluasan pabrik |
| `industrial-automation` | Industrial automation | Otomasi industri |
| `lean-manufacturing` | Lean manufacturing | Manufaktur lean |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Define: measure demand and capacity
2. Design: design layout and line balance; specify machines and controls
3. Build: procure and install line; write work instructions
4. Ramp-up: pilot run and process capability; ramp to rate and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `oee` | Overall equipment effectiveness | good units times ideal cycle time / planned production time x 100 | higher |
| `scrap` | Scrap rate | scrapped units / produced units x 100 | lower |
| `on_time` | On-time delivery | orders on time / orders due x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 9001 (quality management); ISO 45001 (occupational safety), and others). A qualified person must confirm which apply.
