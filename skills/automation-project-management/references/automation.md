# Unattended runs

`project-monitoring` needs no prompts, so any scheduler can run it. Keep the same `--out` folder so each run is compared with the last one.

```
python pm.py project-monitoring project.json --out out --as-of today --cadence weekly --fail-on red
```

| Exit code | Meaning |
|---|---|
| 0 | Run completed |
| 1 | Input errors blocked a project, or `--fail-on` was reached |
| 2 | The command or a file could not be read |

`--as-of today` measures against today's date. Without fresh progress updates this shows work as late, which is the point: apply updates first.

```
python pm.py project-execution project.json --csv updates.csv --by "Coordinator" --save project.json
```

Saving over the project file keeps no copy. Keep the file in version control or back it up first.

## Windows Task Scheduler (Mondays 07:00)

Put the command in `run.cmd` with full paths, then:

```
schtasks /Create /TN "ProjectAutomation" /SC WEEKLY /D MON /ST 07:00 /TR "C:\projects\run.cmd"
```

## cron (Mondays 07:00)

```
0 7 * * 1 cd /srv/projects && python3 /path/to/pm.py project-monitoring project.json --out out --as-of today
```

## GitHub Actions

```yaml
on:
  schedule: [{cron: "0 0 * * 1"}]
jobs:
  automate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 engine/automation-project-management/scripts/pm.py project-monitoring project.json --out out --as-of today
      - uses: actions/upload-artifact@v4
        with: {name: project-status, path: out}
```

Runners start empty, so change detection needs `out/automation-state.json` restored or committed. Project data is often confidential: use a private repository.

## Sending

The run only writes drafts to `out/notifications/`. Delivery by email or chat is a separate step that a person approves. Before any write to another system, show what will change and get a yes; report success only after the tool confirms it.
