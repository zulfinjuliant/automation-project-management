import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

import test_repo
from conftest import REPO

ROOT = Path(REPO)


def test_layout_is_consistent():
    assert test_repo.check() == []


def test_marketplace_points_at_this_plugin():
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    entry = market["plugins"][0]
    assert (ROOT / entry["source"] / ".claude-plugin" / "plugin.json").is_file()
    assert entry["name"] == json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["name"]


def test_guides_only_name_tools_the_installer_knows():
    import install
    for guide in [*ROOT.glob(".*/INSTALL*.md"), ROOT / "README.md"]:
        for tool in re.findall(r"install\.py --tool ([a-z-]+)", guide.read_text(encoding="utf-8")):
            assert tool == "all" or tool in install.FOLDERS, (guide.name, tool)


def test_example_commands_run(tmp_path):
    text = (ROOT / "examples" / "warehouse-fit-out" / "README.md").read_text(encoding="utf-8")
    commands = [shlex.split(line)[1:] for line in text.splitlines() if line.startswith("python ")]
    assert len(commands) == 4
    for script, *args in commands:
        args = [str(ROOT / a) if a.startswith("examples/") else a for a in args]
        done = subprocess.run([sys.executable, str(ROOT / script), *args], cwd=tmp_path, capture_output=True, text=True)
        assert done.returncode == 0, (script, done.stderr)
    assert list((tmp_path / "out").glob("*Gantt*.html"))
