#!/usr/bin/env python3
"""Copy these skills into the skill folders of local AI coding agents. Standard library only.

  python install.py --tool codex                  # for your user account
  python install.py --tool all --project ./myrepo # for one project
  python install.py --tool all --dry-run          # show what would happen
"""
import argparse
import shutil
import sys
from pathlib import Path

NAME = "automation-project-management"
OLD_NAME = "project-management-automation"
CATEGORIES = ("core", "industries", "methodologies", "automation", "deliverables")
# Checked against each tool's documentation in December 2026; see references/platforms.md.
FOLDERS = {"claude-code": ".claude/skills", "codex": ".agents/skills", "cursor": ".agents/skills",
           "grok": ".agents/skills", "opencode": ".agents/skills", "copilot": ".agents/skills",
           "openclaw": ".agents/skills", "windsurf": ".agents/skills", "qoder": ".qoder/skills",
           "antigravity": ".agents/skills", "muse": ".agents/skills", "hermes": ".hermes/skills"}
SOURCE = Path(__file__).resolve().parent.parent


def targets(tools, base):
    """Skills folder -> tools that read it."""
    out = {}
    for tool in FOLDERS if "all" in tools else tools:
        out.setdefault(base / FOLDERS[tool], []).append(tool)
    return out


def is_ours(path, markers=(NAME, OLD_NAME)):
    try:
        text = (path / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError:
        return False
    return f"\nname: {path.name}\n" in text and any(m.replace("-", " ") in text.lower() for m in markers)


def sources():
    """The engine, then the other skills: from the repository categories, or from the folders beside it."""
    if SOURCE.parent.name == "engine":
        pool = [p for c in CATEGORIES for p in sorted((SOURCE.parent.parent / c).glob("*"))]
    else:
        pool = sorted(SOURCE.parent.iterdir())
    return [SOURCE] + [p for p in pool if p != SOURCE and p.is_dir() and is_ours(p, (NAME,))]


def install(dest, force=False, dry_run=False, source=SOURCE):
    """Return a status line. Raises ValueError rather than replacing anything unexpected."""
    if dest.resolve() == source:
        return f"already in place: {dest}"
    if source in dest.resolve().parents:
        raise ValueError(f"{dest} is inside the skill folder itself")
    if dest.exists() or dest.is_symlink():
        if dest.is_symlink() or not is_ours(dest):
            raise ValueError(f"{dest} exists and is not a plain copy of this skill; remove it yourself first")
        if not force:
            raise ValueError(f"{dest} already installed; add --force to replace it (edits there are lost)")
    if dry_run:
        return f"would install: {dest}"
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "out"))
    return f"installed: {dest}"


def install_all(folder, force=False, dry_run=False):
    """Install every skill into one skills folder. Nothing is copied if any of them would be refused."""
    plan = [(folder / source.name, source) for source in sources()]
    for dest, source in plan:
        install(dest, force, True, source)
    return [install(dest, force, dry_run, source) for dest, source in plan]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tool", nargs="+", required=True, choices=[*FOLDERS, "all"])
    ap.add_argument("--project", help="install into this project folder instead of your home folder")
    ap.add_argument("--force", action="store_true", help="replace an earlier install of these skills")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    base = Path(a.project).expanduser() if a.project else Path.home()
    if a.project and not base.is_dir():
        sys.exit(f"ERROR: project folder not found: {base}")
    failed = False
    for folder, tools in targets(a.tool, base).items():
        try:
            for line in install_all(folder, a.force, a.dry_run):
                print(f"{line}  ({', '.join(tools)})")
            if (folder / OLD_NAME).is_dir():
                print(f"NOTE: an earlier version is still at {folder / OLD_NAME}. Remove it and its command skills.")
        except (ValueError, OSError) as e:
            failed = True
            print(f"ERROR: {e}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
