# Example: warehouse fit-out

A supply chain project built from a text outline. Durations are example values, not an estimate for a real site.

Run from the repository root:

```
python deliverables/wbs/scripts/wbs.py --help
python automation/project-planner/scripts/project_planner.py --outline examples/warehouse-fit-out/wbs.txt --id WH-001 --name "Warehouse fit-out" --start 2027-03-01 --save out/warehouse.json
python methodologies/cpm/scripts/cpm.py out/warehouse.json
python deliverables/gantt-chart/scripts/gantt_chart.py out/warehouse.json --out out
```

The plan has no budget, approval or risk scores. Add them from real sources before setting a baseline.
