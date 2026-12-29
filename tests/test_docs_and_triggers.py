import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

import eval_triggers
from conftest import make, task
from manage_project import audit  # noqa: F401  (charter facts are audited through this)
from pm_common import ProjectError, load, save
import pm

REPO = Path(__file__).resolve().parents[1]
PAGES = ["docs/tutorial.md", "docs/tutorial-id.md", "examples/README.md"]


@pytest.mark.parametrize("page", PAGES)
def test_every_documented_command_runs(page, tmp_path):
    """The commands run in order in one folder, the way a reader would type them."""
    blocks = re.findall(r"^```\n(.*?)^```", (REPO / page).read_text(encoding="utf-8"), re.M | re.S)
    commands = [line for block in blocks for line in block.splitlines() if line.startswith("python ")]
    assert commands
    for line in commands:
        _, script, *args = shlex.split(line)
        done = subprocess.run([sys.executable, str(REPO / script), *args], cwd=tmp_path, capture_output=True, text=True)
        # closing an unfinished project is meant to exit 1
        expected = 1 if "project_closure" in script else 0
        assert done.returncode == expected, f"{line}\n{done.stdout}\n{done.stderr}"


def test_charter_facts_need_a_name_and_are_audited(tmp_path):
    save(tmp_path / "p.json", make(task("A")))
    args = ["project-initiation", str(tmp_path / "p.json"), "--set", "sponsor=Ana", "--save", str(tmp_path / "p.json"),
            "--out", str(tmp_path / "out")]
    with pytest.raises(ProjectError, match="--by"):
        pm.main(args)
    with pytest.raises(ProjectError, match="KEY=VALUE"):
        pm.main(args[:3] + ["budget=5", "--by", "PM"] + args[4:])
    pm.main(args + ["--by", "PM", "--set", "objectives=One", "--set", "objectives=Two"])
    data = load(tmp_path / "p.json")
    assert data["project"]["sponsor"] == "Ana" and data["project"]["objectives"] == ["One", "Two"]
    assert [e["by"] for e in data["audit_events"]] == ["PM"] * 3


def test_prompts_reach_their_skill():
    skills = eval_triggers.descriptions()
    cases = json.loads((REPO / "tests" / "triggers.json").read_text(encoding="utf-8"))
    assert {c["skill"] for c in cases} == set(skills), "every skill needs at least one prompt"
    first, misses = eval_triggers.evaluate(cases, skills)
    assert not misses, misses
    assert all(len(text) <= 1024 for text in skills.values())
