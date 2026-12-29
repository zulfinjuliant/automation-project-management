---
name: human-resources
description: "Automation Project Management for recruitment, talent management, workforce planning and employee development: ready-made plans for recruitment, talent-management, workforce-planning, employee-development, industry KPIs, risks and compliance checklist. Use when a project mentions hiring, onboarding, appraisal, succession, headcount, training (SDM, rekrutmen, karyawan, pelatihan), even if nobody asks for a template. English or Indonesian."
---

# Human resources

Covers recruitment, talent management, workforce planning and employee development. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/human_resources.py types
python scripts/human_resources.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/human_resources.py kpi --set time_to_fill=NUMERATOR/DENOMINATOR
python scripts/human_resources.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/human_resources.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `recruitment` | Recruitment | Rekrutmen |
| `talent-management` | Talent management | Manajemen talenta |
| `workforce-planning` | Workforce planning | Perencanaan tenaga kerja |
| `employee-development` | Employee development | Pengembangan karyawan |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Workforce plan: forecast headcount and skill gaps; approve headcount budget
2. Recruitment: publish roles and source candidates; interview and select; make offers and onboard
3. Development: design learning programme; deliver training
4. Review: review probation and outcomes

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `time_to_fill` | Average time to fill | total days to fill / positions filled | lower |
| `offer_acceptance` | Offer acceptance rate | offers accepted / offers made x 100 | higher |
| `turnover` | Employee turnover | leavers / average headcount x 100 | lower |
| `training_completion` | Training completion | completed / enrolled x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Personal data protection law (UU PDP, GDPR); Employment and labour law, and others). A qualified person must confirm which apply.
