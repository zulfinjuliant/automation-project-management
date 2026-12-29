# Tutorial: one project from start to close

Run these from the repository root. Each step writes `project.json`, the only state of the project. Names, figures and dates below are sample values: use your own.

## 1. Pick a plan

```
python industries/construction/scripts/construction.py types
python industries/construction/scripts/construction.py new --type building-construction --id P-001 --name "Clinic annex" --start 2027-03-01 --save project.json
```

## 2. Ask where the project stands

```
python engine/automation-project-management/scripts/pm.py next project.json
```

`next` prints the stage, the checks that fail and the skill to run. Add `--gate planning` in a pipeline: it exits 1 until every required check up to that gate passes.

## 3. Initiate

Record what the sponsor and project manager told you. Nothing here is filled in for you.

```
python core/project-initiation/scripts/project_initiation.py project.json --set "objectives=Open the annex to patients" --set "scope=One three storey annex" --set "sponsor=Sample Sponsor" --set "manager=Sample Manager" --by "Sample Manager" --save project.json --out out
```

## 4. Plan and baseline

Show the plan first. The name after `--baseline-approved-by` is the person who approved it.

```
python core/project-planning/scripts/project_planning.py project.json --baseline-approved-by "Sample Sponsor" --save project.json --out out
```

## 5. Record progress

One activity at a time, or a whole CSV with `--csv`.

```
python core/project-execution/scripts/project_execution.py project.json --task 1.1 --percent 100 --date 2027-03-26 --by "Sample Manager" --status-date 2027-03-26 --save project.json
python industries/construction/scripts/construction.py kpi --project project.json --set rework=4/900 --date 2027-03-26 --save project.json
```

## 6. Run the monitoring cycle

```
python core/project-monitoring/scripts/project_monitoring.py project.json --out out
```

Read `out/summary.md`. Messages in `out/notifications/` are drafts for a person to send. Keep the same `--out` folder so the next run can report what changed.

## 7. Control changes

Ask what a delay would do, without changing anything, then log a real change request.

```
python core/project-control/scripts/project_control.py project.json --what-if 1.2:10
python core/project-control/scripts/project_control.py project.json --new "Add a basement level" --by "Sample Client" --delay 1.2:15 --save project.json
```

## 8. Close

The command exits 1 while activities are incomplete, as this sample still is.

```
python core/project-closure/scripts/project_closure.py project.json --out out
```

A named person accepts the deliverables and closes the project.
