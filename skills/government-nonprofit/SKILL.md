---
name: government-nonprofit
description: "Automation Project Management for public infrastructure, government programmes, policy, social development and NGO projects: ready-made plans for public-infrastructure, government-program, public-policy, social-development, ngo-project, industry KPIs, risks and compliance checklist. Use when a project mentions ministry, local government, public works, donor grant, logframe (pemerintah, kebijakan publik, LSM, sosial), even if nobody asks for a template. English or Indonesian."
---

# Government, public sector and nonprofit

Covers public infrastructure, government programmes, policy, social development and NGO projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/government_nonprofit.py types
python scripts/government_nonprofit.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/government_nonprofit.py kpi --set absorption=NUMERATOR/DENOMINATOR
python scripts/government_nonprofit.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/government_nonprofit.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `public-infrastructure` | Public infrastructure | Infrastruktur publik |
| `government-program` | Government programme | Program pemerintah |
| `public-policy` | Public policy | Kebijakan publik |
| `social-development` | Social development | Pembangunan sosial |
| `ngo-project` | NGO donor project | Proyek LSM berdonor |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Design: needs assessment and stakeholder consultation; theory of change and budget
2. Approval: budget and authority approval; procure goods and services
3. Implementation: deliver activities to beneficiaries; monitor indicators
4. Accountability: financial report and audit; evaluate and publish

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `absorption` | Budget absorption | spent / allocated x 100 | higher |
| `beneficiaries` | Beneficiaries reached | reached / targeted x 100 | higher |
| `cost_per_beneficiary` | Cost per beneficiary | total cost / beneficiaries reached | lower |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Public procurement regulation; Government accounting and audit standards, and others). A qualified person must confirm which apply.
