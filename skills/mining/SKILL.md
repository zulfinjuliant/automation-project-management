---
name: mining
description: "Automation Project Management for exploration, mine development, mining operations and mineral processing: ready-made plans for mining-operations, exploration, mineral-processing, mine-development, industry KPIs, risks and compliance checklist. Use when a project mentions pit, ore, drilling program, concentrator, reserves (tambang, eksplorasi mineral, pengolahan bijih), even if nobody asks for a template. English or Indonesian."
---

# Mining and natural resources

Covers exploration, mine development, mining operations and mineral processing. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/mining.py types
python scripts/mining.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/mining.py kpi --set strip_ratio=NUMERATOR/DENOMINATOR
python scripts/mining.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/mining.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `mining-operations` | Mining operations | Operasi tambang |
| `exploration` | Mineral exploration | Eksplorasi mineral |
| `mineral-processing` | Mineral processing plant | Pabrik pengolahan mineral |
| `mine-development` | Mine development | Pengembangan tambang |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Exploration: drill and sample; estimate resources
2. Feasibility: mine plan and reserves; metallurgical test work; environmental and social study
3. Development: build access and infrastructure; pre-strip and plant construction
4. Production: commission plant and ramp up; hand over to operations

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `strip_ratio` | Strip ratio | waste tonnes / ore tonnes | lower |
| `recovery` | Metallurgical recovery | metal recovered / metal fed x 100 | higher |
| `ltifr` | Lost time injury frequency | lost time injuries / hours worked x 1000000 | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (KCMI, JORC or NI 43-101 reporting code; National mining and forestry permits, and others). A qualified person must confirm which apply.
