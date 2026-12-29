---
name: retail-ecommerce
description: "Automation Project Management for store expansion, merchandising, retail operations and marketplace operations: ready-made plans for store-expansion, merchandising, retail-operations, marketplace-operations, industry KPIs, risks and compliance checklist. Use when a project mentions new store, category plan, online shop, seller account (ritel, toko, marketplace, toko online), even if nobody asks for a template. English or Indonesian."
---

# Retail and e-commerce

Covers store expansion, merchandising, retail operations and marketplace operations. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/retail_ecommerce.py types
python scripts/retail_ecommerce.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/retail_ecommerce.py kpi --set conversion=NUMERATOR/DENOMINATOR
python scripts/retail_ecommerce.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/retail_ecommerce.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `store-expansion` | Store expansion | Ekspansi toko |
| `merchandising` | Merchandising | Merchandising |
| `retail-operations` | Retail operations | Operasional ritel |
| `marketplace-operations` | Marketplace operations | Operasional marketplace |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Case: assess location or channel; approve investment
2. Preparation: plan assortment and pricing; fit out store or build listings; set up payment and fulfilment
3. Launch: run launch campaign; open and monitor sales
4. Review: review margin and stock

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `conversion` | Conversion rate | orders / visits x 100 | higher |
| `sales_per_m2` | Sales per square metre | net sales / selling area m2 | higher |
| `sell_through` | Sell-through rate | units sold / units received x 100 | higher |
| `returns` | Return rate | units returned / units sold x 100 | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Consumer protection law; Personal data protection law (UU PDP, GDPR), and others). A qualified person must confirm which apply.
