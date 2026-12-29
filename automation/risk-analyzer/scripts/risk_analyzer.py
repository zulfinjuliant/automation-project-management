#!/usr/bin/env python3
"""Rule-based delay, cost, vendor and resource warnings, escalations and the risk report. Runs `pm.py risk-analyzer`; try --help."""
import sys
from pathlib import Path

for base in Path(__file__).resolve().parents:
    for engine in (base / "automation-project-management", base / "engine" / "automation-project-management"):
        if (engine / "scripts" / "pm.py").is_file():
            sys.path.insert(0, str(engine / "scripts"))
            from pm import run_skill
            run_skill("risk-analyzer")
sys.exit("ERROR: install the automation-project-management skill beside this one.")
