---
name: agriculture
description: "Automation Project Management for farming, plantations, livestock, aquaculture and agricultural development: ready-made plans for farming, plantation, livestock, aquaculture, agricultural-development, industry KPIs, risks and compliance checklist. Use when a project mentions farm, crop, palm oil, livestock, fishery, shrimp pond (pertanian, perkebunan, sawit, peternakan, tambak), even if nobody asks for a template. English or Indonesian."
---

# Agriculture and agribusiness

Covers farming, plantations, livestock, aquaculture and agricultural development. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/agriculture.py types
python scripts/agriculture.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/agriculture.py kpi --set yield_per_ha=NUMERATOR/DENOMINATOR
python scripts/agriculture.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/agriculture.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `farming` | Crop farming | Pertanian tanaman |
| `plantation` | Plantation development | Pengembangan perkebunan |
| `livestock` | Livestock project | Proyek peternakan |
| `aquaculture` | Aquaculture project | Proyek akuakultur |
| `agricultural-development` | Agricultural development programme | Program pembangunan pertanian |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Preparation: survey land, water and market; prepare land or ponds and irrigation; order seed, stock and feed
2. Establishment: plant or stock
3. Growing: feed, fertilise and irrigate; monitor pests and disease
4. Harvest: harvest and grade; deliver to buyer

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `yield_per_ha` | Yield per hectare | harvest tonnes / hectares | higher |
| `survival` | Survival rate | animals or plants harvested / animals or plants stocked x 100 | higher |
| `fcr` | Feed conversion ratio | feed kg / weight gain kg | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Good Agricultural Practices (GAP); Sustainability certification (ISPO, RSPO) for palm oil, and others). A qualified person must confirm which apply.
