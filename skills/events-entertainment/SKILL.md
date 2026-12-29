---
name: events-entertainment
description: "Automation Project Management for concerts, exhibitions, conferences, festivals and sports events: ready-made plans for concert, exhibition, conference, festival, sports-event, industry KPIs, risks and compliance checklist. Use when a project mentions music concert, expo, seminar, festival, tournament (acara, konser, pameran, konferensi, olahraga), even if nobody asks for a template. English or Indonesian."
---

# Events and entertainment

Covers concerts, exhibitions, conferences, festivals and sports events. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/events_entertainment.py types
python scripts/events_entertainment.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/events_entertainment.py kpi --set sell_rate=NUMERATOR/DENOMINATOR
python scripts/events_entertainment.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/events_entertainment.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `concert` | Concert | Konser |
| `exhibition` | Exhibition | Pameran |
| `conference` | Conference | Konferensi |
| `festival` | Festival | Festival |
| `sports-event` | Sports event | Acara olahraga |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Concept: set concept, date and budget; book venue and apply for permits
2. Programme: contract performers and speakers; sell sponsorship and tickets; crowd and emergency plan
3. Build: set up stage and systems; rehearsal and safety check
4. Event: run the event; dismantle and settle

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `sell_rate` | Tickets sold | tickets sold / capacity x 100 | higher |
| `cost_per_attendee` | Cost per attendee | total cost / attendees | lower |
| `sponsor_coverage` | Cost covered by sponsors | sponsorship income / total cost x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 20121 (sustainable events); Local crowd and public gathering permits, and others). A qualified person must confirm which apply.
