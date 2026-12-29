---
name: finance-accounting
description: "Automation Project Management for financial planning, budgeting, accounting, audit and financial reporting: ready-made plans for financial-planning, budgeting, accounting, auditing, financial-reporting, industry KPIs, risks and compliance checklist. Use when a project mentions month end close, forecast, external audit, IFRS, treasury (keuangan, akuntansi, anggaran, audit), even if nobody asks for a template. English or Indonesian."
---

# Finance and accounting

Covers financial planning, budgeting, accounting, audit and financial reporting. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/finance_accounting.py types
python scripts/finance_accounting.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/finance_accounting.py kpi --set budget_variance=NUMERATOR/DENOMINATOR
python scripts/finance_accounting.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/finance_accounting.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `financial-planning` | Financial planning | Perencanaan keuangan |
| `budgeting` | Budget cycle | Penyusunan anggaran |
| `accounting` | Accounting close improvement | Perbaikan tutup buku akuntansi |
| `auditing` | Audit engagement | Penugasan audit |
| `financial-reporting` | Financial reporting | Pelaporan keuangan |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Planning: set calendar and responsibilities; collect budget submissions
2. Close: reconcile accounts; book accruals and adjustments
3. Reporting: prepare financial statements; management review
4. Audit: fieldwork and evidence; clear findings and sign off

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `budget_variance` | Budget variance | actual minus budget / budget x 100 | lower |
| `days_to_close` | Days to close | total days to close / periods closed | lower |
| `reconciled` | Accounts reconciled | accounts reconciled / accounts due x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (PSAK or IFRS; Tax law and filing deadlines, and others). A qualified person must confirm which apply.
