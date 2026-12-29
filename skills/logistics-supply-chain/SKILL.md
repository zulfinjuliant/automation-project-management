---
name: logistics-supply-chain
description: "Automation Project Management for warehouse, procurement, distribution and inventory projects: ready-made plans for warehouse-management, procurement, distribution, inventory-management, industry KPIs, risks and compliance checklist. Use when a project mentions warehouse move, sourcing, tender, stock, shipping (gudang, pengadaan, distribusi, persediaan), even if nobody asks for a template. English or Indonesian."
---

# Logistics and supply chain

Covers warehouse, procurement, distribution and inventory projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/logistics_supply_chain.py types
python scripts/logistics_supply_chain.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/logistics_supply_chain.py kpi --set otif=NUMERATOR/DENOMINATOR
python scripts/logistics_supply_chain.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/logistics_supply_chain.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `warehouse-management` | Warehouse management | Manajemen gudang |
| `procurement` | Procurement | Pengadaan |
| `distribution` | Distribution network | Jaringan distribusi |
| `inventory-management` | Inventory management | Manajemen persediaan |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Design: analyse demand and flows; design layout and network
2. Sourcing: tender racking and handling equipment; contract carriers
3. Setup: install racking and equipment; set stock rules and count; train staff
4. Go-live: move stock and start operations; stabilise and hand over

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `otif` | On time in full | orders OTIF / orders shipped x 100 | higher |
| `inventory_accuracy` | Inventory accuracy | locations correct / locations counted x 100 | higher |
| `turnover` | Inventory turnover | cost of goods sold / average inventory value | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 28000 (supply chain security); Dangerous goods transport rules, and others). A qualified person must confirm which apply.
