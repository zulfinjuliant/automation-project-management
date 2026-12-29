---
name: education-research
description: "Automation Project Management for educational programmes, curriculum development, academic research and institutional development: ready-made plans for educational-program, curriculum-development, academic-research, institutional-development, industry KPIs, risks and compliance checklist. Use when a project mentions university, school, course, curriculum, grant, study (pendidikan, kurikulum, penelitian, kampus), even if nobody asks for a template. English or Indonesian."
---

# Education and research

Covers educational programmes, curriculum development, academic research and institutional development. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/education_research.py types
python scripts/education_research.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/education_research.py kpi --set completion=NUMERATOR/DENOMINATOR
python scripts/education_research.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/education_research.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `educational-program` | Educational programme | Program pendidikan |
| `curriculum-development` | Curriculum development | Pengembangan kurikulum |
| `academic-research` | Academic research | Riset akademik |
| `institutional-development` | Institutional development | Pengembangan institusi |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Needs: review needs and literature
2. Design: set outcomes and curriculum or method; ethics and funding approval
3. Delivery: prepare materials and instruments; teach or collect data; assess and analyse
4. Dissemination: report, publish and improve

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `completion` | Completion rate | participants completing / participants enrolled x 100 | higher |
| `outcomes_met` | Learning outcomes met | participants meeting outcome / participants assessed x 100 | higher |
| `outputs` | Outputs against plan | outputs delivered / outputs planned x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (National accreditation standards; Research ethics committee rules, and others). A qualified person must confirm which apply.
