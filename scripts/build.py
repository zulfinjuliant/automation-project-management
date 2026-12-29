#!/usr/bin/env python3
"""Package the repository into dist/ as one plugin ZIP with every skill."""
import argparse
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "automation-project-management"
FOLDERS = ("skills", "core", "industries", "methodologies", "automation", "deliverables", "engine",
           ".claude-plugin", ".antigravity-plugin", ".codex-plugin", ".hermes-plugin", ".muse-plugin", ".opencode",
           ".github", "assets", "docs", "examples")
TOP = ("plugin.json", "AGENTS.md", "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md")
SKIP = {"__pycache__", ".pytest_cache", "out"}


def build(dest):
    members = sorted(p for d in FOLDERS for p in (ROOT / d).rglob("*")
                     if p.is_file() and not SKIP & set(p.relative_to(ROOT).parts))
    target = dest / f"{NAME}-plugin.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for path in members + [ROOT / n for n in TOP]:
            z.write(path, path.relative_to(ROOT).as_posix())
    return target


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(ROOT / "dist"), help="folder for the archive")
    out = Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=True)
    print("Created", build(out))
