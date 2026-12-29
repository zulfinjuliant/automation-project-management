<h1>
<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/hero-narrow.svg">
  <img src="assets/readme/hero.svg" alt="Automation project management (for non-ICT). Version 3.2.2. One project file in; forecasts, actions and reports out. Below, the phase schedule of the construction demo with simulated data: status date 9 April, target finish 16 July, forecast finish 22 July." width="100%">
</picture>
</h1>

Agent skills that run the routine work of project management from one project file: validation, scheduling, forecasting, delay and cost detection, actions per owner, draft notifications, reports, Gantt and dashboard. English and Indonesian.

People keep the decisions. Nothing is approved or sent automatically.

**Fields:** business and corporate, engineering and construction, energy and resources, commercial and services, healthcare, education, agriculture, transportation, media, events, government and nonprofit. IT, ICT, telecom and NOC projects are out of scope.

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/loop-narrow.svg">
  <img src="assets/readme/loop.svg" alt="Runs by itself: validate, forecast, compare with the last run, draft actions, build reports. Waits for you: approving a baseline, approving a change, sending a message, closing the project." width="100%">
</picture>

## Version 3.2.2

A wrong value in a project file now stops the command with exit code 2 and names the field:

```
ERROR: tasks[1.1].budget must be a number, not '60000'.
```

- `nan` and `inf` are refused on the command line, in CSV files and in KPI figures.
- No command saves a project file that it would then refuse to open.
- The plugin ZIP and npm package contain every file this page links to.

Upgrading from 3.2.1: amounts, durations and percentages written in quotes, such as `"budget": "1000"`, are now refused. An id written as a number, such as `"id": 1`, still works. All changes: [CHANGELOG.md](CHANGELOG.md).

## Install

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/install-narrow.svg">
  <img src="assets/readme/install.svg" alt="Folder each agent reads. Claude Code: .claude/skills. Google Antigravity, OpenAI Codex, OpenCode, Muse Code and GitHub Copilot: .agents/skills. Hermes Agent: .hermes/skills." width="100%">
</picture>

Clone the repository, then pick your agent. `<owner>/<repo>` below stands for the GitHub address of this repository.

| Agent | Quickest command | Guide |
|---|---|---|
| Claude Code | `claude plugin marketplace add <owner>/<repo>` | [.claude-plugin](.claude-plugin/INSTALL.md) |
| Google Antigravity | `agy plugin install https://github.com/<owner>/<repo>` | [.antigravity-plugin](.antigravity-plugin/INSTALL.md) |
| OpenAI Codex | `python engine/automation-project-management/scripts/install.py --tool codex` | [.codex-plugin](.codex-plugin/INSTALL.md) |
| OpenCode | `python engine/automation-project-management/scripts/install.py --tool opencode` | [.opencode](.opencode/INSTALL.md) |
| Hermes Agent | `python engine/automation-project-management/scripts/install.py --tool hermes` | [.hermes-plugin](.hermes-plugin/INSTALL.md) |
| Muse Code | `python engine/automation-project-management/scripts/install.py --tool muse` | [.muse-plugin](.muse-plugin/INSTALL.md) |
| GitHub Copilot | `copilot plugin marketplace add <owner>/<repo>` | [.github](.github/INSTALL-COPILOT.md) |

All agents at once, or without cloning:

```
python engine/automation-project-management/scripts/install.py --tool all
npx github:<owner>/<repo> --tool all
```

This installs 59 skills side by side. Add `--dry-run` to see what would be written. Upgrading from 2.x and other agents: [platforms.md](engine/automation-project-management/references/platforms.md).

The plugin was tested with GitHub Copilot CLI. The other agents' instructions follow their documentation and have not been run.

## Use

Ask in plain language, for example "Plan a warehouse fit-out starting in March", or run a skill script:

```
python industries/construction/scripts/construction.py new --id P-001 --name "Clinic annex" --start 2027-03-01 --save project.json
python core/project-monitoring/scripts/project_monitoring.py project.json --out out
```

To try it on the included demo, use `engine/automation-project-management/templates/demo-project.json` as the project file.

| Output of a monitoring run | Content |
|---|---|
| `summary.md`, `summary.json` | Health with reasons, changes since the last run, actions |
| `notifications/` | One draft message per owner |
| `progress-updates.csv` | The activities owners need to report on |
| `reports/`, `gantt/`, `dashboard/` | Reports for the cadence, Gantt, dashboard |

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/actions-narrow.svg">
  <img src="assets/readme/actions.svg" alt="Demo run: 14 actions and 5 draft messages. Project Manager 6, Site Engineer 4, Procurement 2, Quality and Safety 1, Steering Committee 1." width="100%">
</picture>

Scheduled and unattended runs: [automation.md](engine/automation-project-management/references/automation.md).

## Project types and stage gates

Each industry has plans for its own kinds of work, 107 in total. `solar` and `geothermal` do not share a schedule, and neither do `recruitment` and `talent-management`.

```
python industries/energy-renewable/scripts/energy_renewable.py types
python industries/energy-renewable/scripts/energy_renewable.py new --type solar --id S-001 --name "Roof array" --start 2027-03-01 --save project.json
python engine/automation-project-management/scripts/pm.py next project.json
```

`next` reads the project file and prints the stage (initiation, planning, execution, closure), each check as PASS or FAIL, and the skill to run. `--gate planning` exits 1 until every required check up to planning passes.

Step by step: [tutorial](docs/tutorial.md), [tutorial Bahasa Indonesia](docs/tutorial-id.md), [one example per field group](examples/README.md).

## What a run finds

These pictures are calculated from the included construction demo. Its data is simulated.

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/behind-narrow.svg">
  <img src="assets/readme/behind.svg" alt="Demo work behind plan. Fabricate facade panels: 45% done against 100% planned, and blocked. External drainage and utilities: 70% against 100%." width="100%">
</picture>

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/critical-narrow.svg">
  <img src="assets/readme/critical.svg" alt="Demo critical path. Frame and slabs (28 April), then envelope and roof (27 May), then mechanical and electrical and interior finishes in parallel (1 July), then testing and commissioning (15 July) and final handover (22 July)." width="100%">
</picture>

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/money-narrow.svg">
  <img src="assets/readme/money.svg" alt="Demo on 9 April: planned $1.47M, earned $1.20M, spent $1.31M. Approved budget $3.09M, forecast at completion $3.37M, $283k over. Schedule index 0.82, cost index 0.92." width="100%">
</picture>

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/risks-narrow.svg">
  <img src="assets/readme/risks.svg" alt="Demo risk matrix with 8 open risks. The two highest, both scoring 20, are a slipping facade panel delivery and rain stopping structural work. Three risks score 12, and the rest score 10, 9 and 6." width="100%">
</picture>

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/resources-narrow.svg">
  <img src="assets/readme/resources.svg" alt="Demo team load. Site Engineer averages 43% of capacity and peaks at 140%. The other six teams average 38% or less." width="100%">
</picture>

## Skills

<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/skills-narrow.svg">
  <img src="assets/readme/skills.svg" alt="58 skills in five groups: 6 core, 11 methodologies, 26 industries, 7 automation and 8 deliverables. All are listed in the tables below." width="100%">
</picture>

All skills are also in one flat folder, [`skills/`](skills/README.md), ready to copy.

Every skill has its own Python script. All of them call one engine, [`automation-project-management`](engine/automation-project-management/SKILL.md), which holds the logic.

### Industries

Each industry skill starts a project from a general plan or a project type, computes its KPIs, keeps the figures in the project file and prints a risk, quality and compliance checklist. The 25 fields map to 26 skills because construction and civil engineering are separate.

| Field | Skill | Covers |
|---|---|---|
| Business, management and corporate | [`business-management`](industries/business-management/SKILL.md) | Business strategy, operations, development and corporate planning |
|  | [`management-consulting`](industries/management-consulting/SKILL.md) | Business transformation, restructuring and strategic consulting engagements |
|  | [`human-resources`](industries/human-resources/SKILL.md) | Recruitment, talent management, workforce planning and employee development |
|  | [`finance-accounting`](industries/finance-accounting/SKILL.md) | Financial planning, budgeting, accounting, audit and financial reporting |
|  | [`legal-compliance`](industries/legal-compliance/SKILL.md) | Contract management, regulatory compliance, legal operations and governance |
| Engineering, construction and infrastructure | [`construction`](industries/construction/SKILL.md) | Building construction from design freeze to handover |
|  | [`civil-engineering`](industries/civil-engineering/SKILL.md) | Roads, bridges, drainage and structural engineering works |
|  | [`mechanical-engineering`](industries/mechanical-engineering/SKILL.md) | Machinery, mechanical systems, equipment installation and maintenance projects |
|  | [`electrical-engineering`](industries/electrical-engineering/SKILL.md) | Electrical installation, power distribution and electrical infrastructure |
|  | [`manufacturing`](industries/manufacturing/SKILL.md) | Production planning, factory expansion, industrial automation and lean manufacturing |
|  | [`architecture-interior`](industries/architecture-interior/SKILL.md) | Architectural design, interior projects, renovation and space planning |
| Energy, natural resources and environment | [`oil-gas`](industries/oil-gas/SKILL.md) | Exploration, drilling, refinery, pipeline and petrochemical projects |
|  | [`energy-renewable`](industries/energy-renewable/SKILL.md) | Solar, wind, hydro, geothermal and power generation projects |
|  | [`mining`](industries/mining/SKILL.md) | Exploration, mine development, mining operations and mineral processing |
|  | [`environmental`](industries/environmental/SKILL.md) | Environmental impact assessment, waste management, ESG and conservation |
| Commercial, supply chain and services | [`logistics-supply-chain`](industries/logistics-supply-chain/SKILL.md) | Warehouse, procurement, distribution and inventory projects |
|  | [`retail-ecommerce`](industries/retail-ecommerce/SKILL.md) | Store expansion, merchandising, retail operations and marketplace operations |
|  | [`hospitality-tourism`](industries/hospitality-tourism/SKILL.md) | Hotel management, tourism development, travel operations and resort projects |
|  | [`food-beverage`](industries/food-beverage/SKILL.md) | Restaurant development, food production, franchise and catering projects |
| Specialized industries | [`healthcare-pharma`](industries/healthcare-pharma/SKILL.md) | Hospital development, pharmaceutical production, clinical operations and medical research |
|  | [`education-research`](industries/education-research/SKILL.md) | Educational programmes, curriculum development, academic research and institutional development |
|  | [`agriculture`](industries/agriculture/SKILL.md) | Farming, plantations, livestock, aquaculture and agricultural development |
|  | [`automotive-transportation`](industries/automotive-transportation/SKILL.md) | Vehicle manufacturing, fleet management, railway, aviation and transport infrastructure |
|  | [`media-marketing-creative`](industries/media-marketing-creative/SKILL.md) | Advertising campaigns, film production, branding, content production and public relations |
|  | [`events-entertainment`](industries/events-entertainment/SKILL.md) | Concerts, exhibitions, conferences, festivals and sports events |
|  | [`government-nonprofit`](industries/government-nonprofit/SKILL.md) | Public infrastructure, government programmes, policy, social development and NGO projects |

### Core

| Skill | Does |
|---|---|
| [`project-closure`](core/project-closure/SKILL.md) | Check closure readiness and write the closure and lessons learned reports |
| [`project-control`](core/project-control/SKILL.md) | Log a change request with its impact, move it through approval, or simulate a delay without changing anything |
| [`project-execution`](core/project-execution/SKILL.md) | Record actual progress and cost, one task or a whole CSV from the team |
| [`project-initiation`](core/project-initiation/SKILL.md) | Check how ready a project is to start and produce its charter |
| [`project-monitoring`](core/project-monitoring/SKILL.md) | Run the whole cycle: validate, forecast, compare with the last run, list actions per owner, draft messages, build reports, Gantt and dashboard |
| [`project-planning`](core/project-planning/SKILL.md) | Date the schedule, draft RACI rows and set the baseline after a named approval |

### Methodologies

| Skill | Does |
|---|---|
| [`agile`](methodologies/agile/SKILL.md) | Velocity, burndown and sprints left, from a backlog |
| [`cpm`](methodologies/cpm/SKILL.md) | Critical and near-critical activities, planned or forecast |
| [`critical-chain`](methodologies/critical-chain/SKILL.md) | Size a project buffer and report how much of it is used |
| [`earned-value-management`](methodologies/earned-value-management/SKILL.md) | BAC, PV, EV, AC, variances, CPI, SPI, TCPI and three EAC forecasts |
| [`kanban`](methodologies/kanban/SKILL.md) | Work in progress per owner against a limit, cycle time and throughput |
| [`lean`](methodologies/lean/SKILL.md) | Flow efficiency, bottleneck and takt time from a value stream |
| [`pmbok`](methodologies/pmbok/SKILL.md) | Show which of the ten PMBOK knowledge areas have data in a project |
| [`prince2`](methodologies/prince2/SKILL.md) | Manage by exception: compare each stage with time and cost tolerances |
| [`scrum`](methodologies/scrum/SKILL.md) | Draft the next sprint from an ordered backlog and recent velocity |
| [`six-sigma`](methodologies/six-sigma/SKILL.md) | DPMO and sigma level from defect counts, Pp and Ppk from measurements |
| [`waterfall`](methodologies/waterfall/SKILL.md) | Phase gate status, and work that started before the previous phase finished |

### Automation

| Skill | Does |
|---|---|
| [`budget-analyzer`](automation/budget-analyzer/SKILL.md) | Cost by phase, the largest overruns and whether contingency covers the forecast |
| [`progress-analyzer`](automation/progress-analyzer/SKILL.md) | What is behind plan, blocked, slipping or about to start |
| [`project-planner`](automation/project-planner/SKILL.md) | Create a project file from an industry template, a CSV task list or an indented outline |
| [`report-generator`](automation/report-generator/SKILL.md) | Any report type in Markdown, DOCX, PDF, Excel, CSV or JSON |
| [`resource-optimizer`](automation/resource-optimizer/SKILL.md) | Load per resource, overallocation and delays within float that level it |
| [`risk-analyzer`](automation/risk-analyzer/SKILL.md) | Rule-based delay, cost, vendor and resource warnings, escalations and the risk report |
| [`schedule-optimizer`](automation/schedule-optimizer/SKILL.md) | Rank ways to finish earlier by shortening or overlapping critical activities |

### Deliverables

| Skill | Does |
|---|---|
| [`budget-plan`](deliverables/budget-plan/SKILL.md) | Monthly time-phased budget with cumulative totals |
| [`gantt-chart`](deliverables/gantt-chart/SKILL.md) | Interactive HTML, Excel and CSV Gantt chart |
| [`project-charter`](deliverables/project-charter/SKILL.md) | The charter in Markdown, DOCX and PDF from the project file |
| [`project-plan`](deliverables/project-plan/SKILL.md) | Project management plan with the dated schedule |
| [`project-reports`](deliverables/project-reports/SKILL.md) | The report pack for one audience, with a dashboard |
| [`raci-matrix`](deliverables/raci-matrix/SKILL.md) | Draft missing RACI rows and export the matrix to CSV |
| [`risk-register`](deliverables/risk-register/SKILL.md) | List and export risks by score, or add and close RAID records |
| [`wbs`](deliverables/wbs/SKILL.md) | Export the WBS to Excel and CSV, or build it from an outline |

## Layout

```
skills/                    every skill in one flat folder, generated from the folders below
core/                      project lifecycle skills
industries/                one skill per field, each with profile.json and types.json
methodologies/             method skills
automation/                planning, optimizing and analysis skills
deliverables/              document skills
engine/                    the shared engine, references and demo project
.claude-plugin/            manifest, marketplace and install guide
.antigravity-plugin/       manifest and install guide
.codex-plugin/             install guide
.hermes-plugin/            install guide
.muse-plugin/              install guide
.opencode/                 install guide
.github/                   CI and the Copilot guide
plugin.json                plugin manifest
cli/                       npx entry point for the installer
docs/                      tutorials, English and Indonesian
examples/                  runnable examples
scripts/                   repository check, build and README pictures
tests/                     pytest suite
assets/                    README pictures and their font
```

## Requirements

Python 3.9 or later. Optional: `openpyxl` (Excel), `python-docx` (Word), `reportlab` (PDF), `pytest` (tests). Node 18 or later only for `npx`.

## Develop

Edit skills in the category folders, never in `skills/`.

```
python scripts/sync_skills.py
python scripts/test_repo.py
python -m pytest -q tests
python scripts/eval_triggers.py
python scripts/build.py
```

`eval_triggers.py` checks that sample prompts rank the right skill by shared words. It is a proxy: it does not run a model.

The pictures in this file come from `python scripts/make_readme_art.py` (needs `fonttools` and `brotli`). Run it again after changing a skill, an install folder or the demo project, then check the alt texts above against the new pictures. The font is Jost, under the [SIL Open Font Licence](assets/fonts/jost/OFL.txt).

`build.py` writes the plugin ZIP to `dist/`. `bash setup.sh` installs the skills into this checkout for local testing.

## Limitations

- State lives in the project JSON and `out/automation-state.json`. Keep both.
- Dates run from 1900 to 9000. A duration or a delay can be at most 36500 days.
- No connector is included: nothing is sent to an external service.
- Warnings are rule-based. No statistical prediction.
- Levelling and schedule compression are suggestions, not an optimum. The CPM ignores resource limits.
- PV spreads each task budget evenly over its duration. One working calendar per project.
- Indonesian: the monitoring summary and draft messages are in Indonesian. Reports translate titles, headings, table headers and status words only. Dashboard, Gantt, Excel and method outputs stay in English.
- Industry templates are starting points, not standards. Durations are placeholders, and a qualified person must confirm which regulations apply.
- No `.mpp` support.
- The audit trail and baseline check live in an editable file; they are not tamper-proof.

## Licence

MIT. See [LICENSE](LICENSE).
