---
name: legal-compliance
description: "Automation Project Management for contract management, regulatory compliance, legal operations and governance: ready-made plans for contract-management, regulatory-compliance, legal-operations, governance, industry KPIs, risks and compliance checklist. Use when a project mentions contracts, policy, regulator, data protection, board charter (hukum, kepatuhan, kontrak, tata kelola), even if nobody asks for a template. English or Indonesian."
---

# Legal and compliance

Covers contract management, regulatory compliance, legal operations and governance. Part of Automation Project Management; needs the `automation-project-management` skill installed beside this one. Paths are relative to this folder; use `py` or `python3` if `python` is missing.

```
python scripts/legal_compliance.py types
python scripts/legal_compliance.py new --id P-001 --name "Name" --start 2027-01-04 --save project.json --type TYPE
python scripts/legal_compliance.py kpi --set contract_cycle=NUMERATOR/DENOMINATOR
python scripts/legal_compliance.py kpi --project project.json --set KEY=NUMERATOR/DENOMINATOR --date 2027-01-29 --save project.json
python scripts/legal_compliance.py checklist
```

`new` writes a template draft. Add `--lang id` for Indonesian. Durations, roles and dependencies are placeholders: confirm them with the team. Budget, end date and risk scores are left empty on purpose.

## Project types

| `--type` | English | Indonesian |
|---|---|---|
| `contract-management` | Contract management | Manajemen kontrak |
| `regulatory-compliance` | Regulatory compliance | Kepatuhan regulasi |
| `legal-operations` | Legal operations | Operasional legal |
| `governance` | Governance | Tata kelola |

Pick the type that matches the request. Without `--type` the plan is the general one below.

## Template phases

1. Scoping: identify obligations and contracts
2. Assessment: review contracts and clauses; gap assessment against rules
3. Remediation: draft policies and amendments; negotiate and execute; train affected staff
4. Assurance: test controls and file evidence

## KPIs

| Key | Measure | Formula | Better |
|---|---|---|---|
| `contract_cycle` | Contract cycle time | total days to sign / contracts signed | lower |
| `obligations_met` | Obligations met on time | met on time / due x 100 | higher |
| `findings_closed` | Findings closed | closed / raised x 100 | higher |

Compute only from numbers the user gives. Targets are the user's to set.

## Before relying on this plan

`checklist` prints risks to assess, quality checks and the rules to confirm (ISO 37301 (compliance management); ISO 37001 (anti-bribery), and others). A qualified person must confirm which apply.
