# Examples

One short run per field group. Run from the repository root. The test suite runs every command on this page. Names and figures are sample values.

## Business, management and corporate: hiring drive

```
python industries/human-resources/scripts/human_resources.py new --type recruitment --id HR-001 --name "Hiring 2027" --start 2027-02-01 --save hiring.json
python deliverables/gantt-chart/scripts/gantt_chart.py hiring.json --out out
```

## Engineering, construction and infrastructure: substation upgrade

```
python industries/electrical-engineering/scripts/electrical_engineering.py new --type power-distribution --id EL-001 --name "Substation upgrade" --start 2027-02-01 --save substation.json
python methodologies/cpm/scripts/cpm.py substation.json
```

## Energy, natural resources and environment: impact assessment

```
python industries/environmental/scripts/environmental.py new --type impact-assessment --id EN-001 --name "Plant extension study" --start 2027-02-01 --save study.json
python industries/environmental/scripts/environmental.py checklist
```

## Commercial, supply chain and services: restaurant opening

```
python industries/food-beverage/scripts/food_beverage.py new --type restaurant-development --id FB-001 --name "Second outlet" --start 2027-02-01 --save outlet.json
python deliverables/raci-matrix/scripts/raci_matrix.py outlet.json --out out
```

## Specialized industries: music festival

```
python industries/events-entertainment/scripts/events_entertainment.py new --type festival --lang id --id EV-001 --name "Festival kota" --start 2027-02-01 --save festival.json
python core/project-monitoring/scripts/project_monitoring.py festival.json --out out --lang id
```

## From your own task list

[warehouse-fit-out](warehouse-fit-out/README.md) starts from an indented outline.
