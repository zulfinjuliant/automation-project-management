---
name: food-beverage
description: "Automation Project Management for restaurant development, food production, franchise and catering projects: ready-made plans for restaurant-development, food-production, franchise, catering, industry KPIs, risks and compliance checklist. Use when a project mentions restaurant, cafe, central kitchen, menu, halal (restoran, pangan, katering, waralaba), even if nobody asks for a template. English or Indonesian."
---

# Food and beverage

Covers restaurant development, food production, franchise and catering projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/food_beverage.py types
python scripts/food_beverage.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/food_beverage.py kpi --set food_cost=NUMERATOR/DENOMINATOR
python scripts/food_beverage.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/food_beverage.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `restaurant-development` | Restaurant development | Pengembangan restoran |
| `food-production` | Food production | Produksi pangan |
| `franchise` | Franchise programme | Program waralaba |
| `catering` | Catering contract | Proyek katering |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Concept: define concept, menu and costing
2. Compliance: apply for licences and halal certification; food safety plan
3. Setup: fit out kitchen or line; select suppliers; trial production and training
4. Launch: open and monitor quality; review food cost and waste

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `food_cost` | Food cost percentage | cost of ingredients / food sales x 100 | lower |
| `waste` | Food waste rate | kg wasted / kg purchased x 100 | lower |
| `labour_cost` | Labour cost percentage | labour cost / sales x 100 | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (HACCP and ISO 22000; Food authority registration (BPOM, PIRT), and others). A qualified person must confirm which apply.
