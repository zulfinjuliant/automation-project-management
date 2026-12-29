---
name: oil-gas
description: "Automation Project Management for exploration, drilling, refinery, pipeline and petrochemical projects: ready-made plans for exploration, refinery, drilling, pipeline, petrochemical, industry KPIs, risks and compliance checklist. Use when a project mentions well, rig, refinery turnaround, FEED, petrochemical plant (migas, kilang, pengeboran, pipa gas), even if nobody asks for a template. English or Indonesian."
---

# Oil, gas and petrochemical

Covers exploration, drilling, refinery, pipeline and petrochemical projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/oil_gas.py types
python scripts/oil_gas.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/oil_gas.py kpi --set trir=NUMERATOR/DENOMINATOR
python scripts/oil_gas.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/oil_gas.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `exploration` | Oil and gas exploration | Eksplorasi migas |
| `refinery` | Refinery project | Proyek kilang |
| `drilling` | Drilling campaign | Kampanye pengeboran |
| `pipeline` | Pipeline project | Proyek pipa |
| `petrochemical` | Petrochemical plant | Pabrik petrokimia |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Appraise: evaluate resource and options; stage gate decision
2. Define: front-end engineering design; hazard and operability study; final investment decision
3. Execute: procure long lead equipment; fabricate and construct
4. Start-up: pre-commission and pressure test; pre-start safety review; start up and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `trir` | Total recordable incident rate | recordable incidents / hours worked x 200000 | lower |
| `weld_repair` | Weld repair rate | welds rejected / welds inspected x 100 | lower |
| `schedule_plan` | Engineering progress | documents issued / documents planned x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (API standards relevant to the facility; ASME B31 (pressure piping), and others). A qualified person must confirm which apply.
