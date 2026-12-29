#!/usr/bin/env python3
"""Critical and near-critical activities, planned or forecast. Runs `pm.py cpm`; try --help."""
import sys
from pathlib import Path

for base in Path(__file__).resolve().parents:
    for engine in (base / "automation-project-management", base / "engine" / "automation-project-management"):
        if (engine / "scripts" / "pm.py").is_file():
            sys.path.insert(0, str(engine / "scripts"))
            from pm import run_skill
            run_skill("cpm")
sys.exit("ERROR: install the automation-project-management skill beside this one.")
