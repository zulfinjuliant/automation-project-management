#!/usr/bin/env python3
"""Record actual progress and cost, one task or a whole CSV from the team. Runs `pm.py project-execution`; try --help."""
import sys
from pathlib import Path

for base in Path(__file__).resolve().parents:
    for engine in (base / "automation-project-management", base / "engine" / "automation-project-management"):
        if (engine / "scripts" / "pm.py").is_file():
            sys.path.insert(0, str(engine / "scripts"))
            from pm import run_skill
            run_skill("project-execution")
sys.exit("ERROR: install the automation-project-management skill beside this one.")
