---
name: environmental
description: "Automation Project Management for environmental impact assessment, waste management, ESG and conservation: ready-made plans for impact-assessment, waste-management, esg, conservation, industry KPIs, risks and compliance checklist. Use when a project mentions EIA, AMDAL, emissions, recycling, sustainability, protected area (lingkungan, limbah, keberlanjutan, konservasi), even if nobody asks for a template. English or Indonesian."
---

# Environmental and sustainability

Covers environmental impact assessment, waste management, ESG and conservation. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/environmental.py types
python scripts/environmental.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/environmental.py kpi --set diversion=NUMERATOR/DENOMINATOR
python scripts/environmental.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/environmental.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `impact-assessment` | Environmental impact assessment | Kajian dampak lingkungan |
| `waste-management` | Waste management | Pengelolaan limbah |
| `esg` | ESG programme | Program ESG |
| `conservation` | Conservation project | Proyek konservasi |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Screening: screen obligations and scope
2. Baseline: sample air, water and soil; consult affected communities; collect emissions and waste data
3. Assessment: assess impacts and mitigation; submit for approval
4. Implementation: run mitigation and monitoring; publish sustainability report

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `diversion` | Waste diverted from landfill | tonnes diverted / tonnes generated x 100 | higher |
| `emission_intensity` | Emission intensity | tonnes CO2e / units of output | lower |
| `exceedances` | Samples within limits | samples within limit / samples tested x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (AMDAL or UKL-UPL rules (or local EIA law); ISO 14001 (environmental management), and others). A qualified person must confirm which apply.
