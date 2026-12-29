#!/usr/bin/env python3
"""Run the whole cycle: validate, forecast, compare with the last run, list actions per owner, draft messages, build reports, Gantt and dashboard. Runs `pm.py project-monitoring`; try --help."""
import sys
from pathlib import Path

for base in Path(__file__).resolve().parents:
    for engine in (base / "automation-project-management", base / "engine" / "automation-project-management"):
        if (engine / "scripts" / "pm.py").is_file():
            sys.path.insert(0, str(engine / "scripts"))
            from pm import run_skill
            run_skill("project-monitoring")
sys.exit("ERROR: install the automation-project-management skill beside this one.")
