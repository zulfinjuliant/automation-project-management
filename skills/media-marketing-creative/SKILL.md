---
name: media-marketing-creative
description: "Automation Project Management for advertising campaigns, film production, branding, content production and public relations: ready-made plans for advertising-campaign, film-production, branding, content-production, public-relations, industry KPIs, risks and compliance checklist. Use when a project mentions campaign, shoot, rebrand, content calendar, press (iklan, film, pemasaran, merek, hubungan masyarakat), even if nobody asks for a template. English or Indonesian."
---

# Media, marketing and creative

Covers advertising campaigns, film production, branding, content production and public relations. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/media_marketing_creative.py types
python scripts/media_marketing_creative.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/media_marketing_creative.py kpi --set cpa=NUMERATOR/DENOMINATOR
python scripts/media_marketing_creative.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/media_marketing_creative.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `advertising-campaign` | Advertising campaign | Kampanye iklan |
| `film-production` | Film production | Produksi film |
| `branding` | Branding | Branding |
| `content-production` | Content production | Produksi konten |
| `public-relations` | Public relations | Hubungan masyarakat |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Brief: agree brief, audience and budget
2. Creative: develop concept and script; client approval
3. Production: pre-production and bookings; shoot or produce assets; edit and finalise; plan media placement
4. Launch: publish and monitor; report results

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `cpa` | Cost per acquisition | campaign spend / conversions | lower |
| `ctr` | Click-through rate | clicks / impressions x 100 | higher |
| `roas` | Return on ad spend | attributed revenue / ad spend | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (Advertising code of ethics; Copyright and talent release law, and others). A qualified person must confirm which apply.
