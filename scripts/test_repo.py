#!/usr/bin/env python3
"""Check the repository layout without third-party packages: skills, manifests and versions."""
import json
import re
import sys
from pathlib import Path

import sync_skills

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = ("core", "industries", "methodologies", "automation", "deliverables", "engine")
MANIFESTS = ("plugin.json", ".claude-plugin/plugin.json", ".antigravity-plugin/plugin.json", "package.json")


def skill_folders():
    return [p for c in CATEGORIES for p in sorted((ROOT / c).iterdir()) if p.is_dir()]


def check():
    errors, seen = [], set()
    for folder in skill_folders():
        skill = folder / "SKILL.md"
        if folder.name in seen:
            errors.append(f"{folder.name}: two skills share this name")
        seen.add(folder.name)
        if folder.parent.name == "industries" and not (folder / "types.json").is_file():
            errors.append(f"{folder.name}: types.json is missing")
        if not list((folder / "scripts").glob("*.py")):
            errors.append(f"{folder.name}: no Python script")
        if not skill.is_file():
            errors.append(f"{folder.name}: SKILL.md is missing")
            continue
        parts = skill.read_text(encoding="utf-8").replace("\r\n", "\n").split("---\n", 2)
        if len(parts) < 3 or parts[0]:
            errors.append(f"{folder.name}: frontmatter is missing")
            continue
        fields = dict(line.split(":", 1) for line in parts[1].splitlines() if ":" in line)
        if fields.get("name", "").strip() != folder.name:
            errors.append(f"{folder.name}: name does not match the folder")
        if "automation project management" not in fields.get("description", "").lower():
            errors.append(f"{folder.name}: description must name Automation Project Management (the installer relies on it)")
        if len(fields.get("description", "").strip()) > 1026:  # 1024 plus the quotes; Copilot CLI rejects more
            errors.append(f"{folder.name}: description is longer than 1024 characters")
        if "<" in parts[1] or ">" in parts[1]:
            errors.append(f"{folder.name}: frontmatter contains angle brackets")
    versions = {}
    for name in MANIFESTS:
        try:
            manifest = json.loads((ROOT / name).read_text(encoding="utf-8"))
            versions[name] = manifest["version"]
        except (OSError, ValueError, KeyError) as e:
            errors.append(f"{name}: {e!r}")
            continue
        if name != "package.json" and "skills" in manifest:
            errors.append(f"{name}: leave skills out, so only skills/ is loaded")
    stale = sync_skills.differences(ROOT)
    if stale:
        errors.append(f"skills/ is out of date ({len(stale)} files): run python scripts/sync_skills.py")
    if len(set(versions.values())) > 1:
        errors.append(f"versions differ: {versions}")
    shown = set(re.findall(r"Version (\d+\.\d+\.\d+)", (ROOT / "README.md").read_text(encoding="utf-8")))
    if shown != {versions.get("package.json")}:
        errors.append(f"README.md shows version {sorted(shown) or 'none'}, package.json has {versions.get('package.json')}")
    return errors


if __name__ == "__main__":
    problems = check()
    for problem in problems:
        print("[FAIL]", problem)
    if not problems:
        print(f"[PASS] {len(skill_folders())} skills, manifests and versions are consistent")
    sys.exit(1 if problems else 0)
