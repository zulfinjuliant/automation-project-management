---
name: hospitality-tourism
description: "Automation Project Management for hotel management, tourism development, travel operations and resort projects: ready-made plans for hotel-management, tourism-development, travel-operations, resort, industry KPIs, risks and compliance checklist. Use when a project mentions hotel opening, resort, tour package, destination, guest experience (perhotelan, pariwisata, resor, perjalanan), even if nobody asks for a template. English or Indonesian."
---

# Hospitality and tourism

Covers hotel management, tourism development, travel operations and resort projects. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/hospitality_tourism.py types
python scripts/hospitality_tourism.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/hospitality_tourism.py kpi --set occupancy=NUMERATOR/DENOMINATOR
python scripts/hospitality_tourism.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/hospitality_tourism.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `hotel-management` | Hotel management | Manajemen hotel |
| `tourism-development` | Tourism development | Pengembangan pariwisata |
| `travel-operations` | Travel operations | Operasional perjalanan |
| `resort` | Resort project | Proyek resor |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Concept: market and feasibility study; approve concept and budget
2. Preparation: furnish rooms and public areas; set menus and suppliers; open booking channels; hire and train team
3. Opening: soft opening and fixes; grand opening
4. Review: review occupancy and guest feedback

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `occupancy` | Occupancy rate | rooms sold / rooms available x 100 | higher |
| `adr` | Average daily rate | room revenue / rooms sold | higher |
| `revpar` | Revenue per available room | room revenue / rooms available | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Tourism business licensing; Fire and life safety code, and others). A qualified person must confirm which apply.
