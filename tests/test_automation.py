import copy
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

import authoring
import automate
import pm
from calculate_cpm import schedule
from conftest import DEMO, ROOT, make, task
from level_resources import level
from pm_common import ProjectError, load, save

REPO = Path(ROOT).parent.parent
SKILLS = sorted((p for c in ("core", "industries", "methodologies", "automation", "deliverables")
                 for p in (REPO / c).iterdir() if p.is_dir()), key=lambda p: p.name)
INDUSTRIES = [p.name for p in SKILLS if p.parent.name == "industries"]
# these need their own input file, not only a project
NEEDS_INPUT = ("project-planner", "project-execution", "agile", "scrum", "lean", "six-sigma")


def test_every_command_has_a_skill_and_back():
    assert sorted(p.name for p in SKILLS if p.name not in INDUSTRIES) == sorted(pm.COMMANDS)
    assert (len(pm.COMMANDS), len(INDUSTRIES), len(SKILLS)) == (32, 26, 58)


@pytest.mark.parametrize("folder", SKILLS, ids=lambda p: p.name)
def test_skill_script_runs_on_its_own(folder):
    assert f"\nname: {folder.name}\n" in (folder / "SKILL.md").read_text(encoding="utf-8")
    script = folder / "scripts" / (folder.name.replace("-", "_") + ".py")
    done = subprocess.run([sys.executable, str(script), "--help"], capture_output=True, text=True)
    command = "industry" if folder.name in INDUSTRIES else folder.name
    assert done.returncode == 0 and f"pm.py {command}" in done.stdout, done.stderr


def run(*argv):
    return pm.main([str(x) for x in argv]) or 0


@pytest.mark.parametrize("command", [c for c in pm.COMMANDS if c not in NEEDS_INPUT])
def test_every_command_runs_on_the_demo_without_touching_it(command, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    before = Path(DEMO).read_bytes()
    assert run(command, DEMO) in (0, 1)
    assert Path(DEMO).read_bytes() == before


def test_commands_that_need_their_own_input(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    Path("b.csv").write_text("id,points,sprint,status\nA,5,S1,Done\nB,3,,Not Started\n", encoding="utf-8")
    Path("v.csv").write_text("step,process_time,wait_time\nCut,4,60\nWeld,12,20\n", encoding="utf-8")
    run("agile", "--csv", "b.csv")
    run("scrum", "--csv", "b.csv", "--capacity", "8")
    run("lean", "--csv", "v.csv")
    run("six-sigma", "--defects", "27", "--units", "500", "--opportunities", "6")
    out = capsys.readouterr().out
    assert "sigma level 3.87" in out and Path("out/sprint-plan.csv").stat().st_size


def test_one_person_gets_one_draft_whether_named_or_by_id(tmp_path):
    data = make(task("A", 2, owner="PM"), task("B", 2, ["A"], owner="PM"),
                resources=[{"id": "PM", "name": "Project Manager"}])
    data["project"].update(manager="Project Manager", status_date="2026-03-06")
    automate.run(data, str(tmp_path))
    assert [p.name for p in (tmp_path / "notifications").iterdir()] == ["PM.md"]


def test_automate_writes_actions_and_reports_changes(tmp_path):
    data = load(DEMO)
    first = automate.run(data, str(tmp_path))
    assert first["status"] == "ok" and first["actions"] and "First automation run" in first["changes"][0]
    for name in ("summary.md", "progress-updates.csv", "automation-state.json"):
        assert (tmp_path / name).stat().st_size
    assert list((tmp_path / "notifications").glob("*.md")) and all(os.path.isfile(f) for f in first["files"])
    assert automate.run(data, str(tmp_path))["changes"] == ["No change since the last run."]
    data["tasks"][-1]["status"] = "Blocked"
    assert any(c.startswith("New: Blocked task") for c in automate.run(data, str(tmp_path))["changes"])


def test_a_late_start_is_still_asked_for(tmp_path):
    data = make(task("A", 2), task("B", 2, ["A"]))
    data["project"]["status_date"] = "2026-03-06"
    s = automate.run(data, str(tmp_path))
    asked = (tmp_path / "progress-updates.csv").read_text(encoding="utf-8-sig").splitlines()
    assert [line.split(",")[0] for line in asked[1:]] == ["A", "B"]
    assert [x["item"] for x in s["actions"] if x["kind"] == "Confirm start"] == ["A", "B"]


def test_new_decisions_show_as_changes_and_foreign_files_stay(tmp_path):
    data = make(task("A", 2))
    data["project"]["status_date"] = "2026-03-02"
    automate.run(data, str(tmp_path))
    mine = tmp_path / "notifications" / "my-notes.md"
    mine.write_text("keep", encoding="utf-8")
    authoring.add_change_request(data, "More scope", "Client")
    assert "New: Decision needed CR-001" in automate.run(data, str(tmp_path))["changes"]
    assert mine.read_text(encoding="utf-8") == "keep"


def test_automate_blocks_on_input_errors(tmp_path):
    s = automate.run(make(task("A", 1, ["nope"])), str(tmp_path))
    assert s["status"] == "blocked" and not (tmp_path / "reports").exists()


def test_owner_names_cannot_leave_the_output_folder(tmp_path):
    out = tmp_path / "out"
    data = make(task("A", 1, owner="../../evil"))
    data["project"]["status_date"] = "2026-03-03"
    automate.run(data, str(out))
    assert "______evil.md" in os.listdir(out / "notifications")
    assert os.listdir(tmp_path) == ["out"]


def test_project_id_with_a_path_is_rejected(tmp_path):
    data = make(task("A"))
    data["project"]["id"] = "../x"
    save(tmp_path / "p.json", data)
    with pytest.raises(ProjectError, match="file name"):
        load(tmp_path / "p.json")


def test_csv_updates_apply_together_or_not_at_all(tmp_path):
    save(tmp_path / "p.json", make(task("A", 2), task("B", 2, ["A"])))
    updates = tmp_path / "u.csv"
    args = ("project-execution", tmp_path / "p.json", "--csv", updates, "--by", "PM", "--save", tmp_path / "new.json")
    updates.write_text("task,percent,date\nA,100,2026-03-03\nZZ,10,2026-03-03\n", encoding="utf-8")
    with pytest.raises(ProjectError, match="row 3"):
        run(*args)
    assert not (tmp_path / "new.json").exists()
    updates.write_text("task,percent,date\nA,100,2026-03-03\nB,,\n", encoding="utf-8")
    run(*args)
    done = load(tmp_path / "new.json")
    assert done["tasks"][0]["status"] == "Completed" and "progress" not in done["tasks"][1]
    assert done["audit_events"][-1]["by"] == "PM" and done["project"]["version"] == 2


def test_outline_becomes_a_chained_wbs():
    tasks = authoring.parse_outline("Prepare\n  Survey | 3 | ENG\n  Design | 5 | ENG\n  Gate | 0 | PM\nBuild\n  Install | 4 | ENG | 1.1\n")
    assert [t["id"] for t in tasks] == ["1", "1.1", "1.2", "1.3", "2", "2.1"]
    assert tasks[0]["type"] == "summary" and tasks[3]["type"] == "milestone"
    assert tasks[2]["predecessors"][0]["id"] == "1.1" and tasks[5]["predecessors"][0]["id"] == "1.1"
    with pytest.raises(ProjectError, match="line 1"):
        authoring.parse_outline("No duration")


def test_create_from_outline_never_overwrites(tmp_path):
    (tmp_path / "w.txt").write_text("Phase\n  A | 2 | ENG\n  B | 1 | ENG\n", encoding="utf-8")
    args = ("project-planner", "--id", "P1", "--name", "X", "--start", "2027-01-04",
            "--outline", tmp_path / "w.txt", "--save", tmp_path / "p.json")
    run(*args)
    assert schedule(load(tmp_path / "p.json"))["reliable"]
    with pytest.raises(ProjectError, match="already exists"):
        run(*args)


def test_raci_draft_has_one_accountable_and_keeps_existing_rows():
    people = [{"id": "PM", "role": "Project Manager"}, {"id": "R1", "role": "Engineer"}]
    data = make(task("A"), task("B", owner="PM"), task("C"), resources=people, raci={"C": {"R1": "RA"}})
    assert authoring.draft_raci(data) == ["A", "B"]
    assert data["raci"] == {"A": {"R1": "R", "PM": "A"}, "B": {"PM": "RA"}, "C": {"R1": "RA"}}


def test_raid_records_are_numbered_checked_and_audited():
    data = make(task("A"), risks=[{"id": "RSK-007"}])
    with pytest.raises(ProjectError, match="probability"):
        authoring.add_record(data, "risk", {"description": "x", "probability": "9", "impact": "1"}, "PM")
    assert authoring.add_record(data, "risk", {"description": "x", "probability": "2", "impact": "3"}, "PM") == "RSK-008"
    authoring.set_record_status(data, "RSK-008", "Closed", "PM")
    assert data["risks"][-1]["status"] == "Closed" and len(data["audit_events"]) == 2


def test_change_request_records_impact_without_changing_the_plan():
    data = make(task("A", 2), task("B", 2, ["A"]))
    plan = copy.deepcopy(data["tasks"])
    cr = authoring.add_change_request(data, "More scope", "Client", [("B", 3)], 100)
    assert cr["status"] == "Submitted" and "+3 working days" in cr["schedule_impact"] and data["tasks"] == plan


def test_levelling_uses_float_and_keeps_the_finish():
    full = [{"resource": "R1", "allocation": 100}]
    data = make(task("S"), task("LONG", 6, ["S"], assignments=full), task("SHORT", 2, ["S"], assignments=full),
                task("OTHER", 8, ["S"]), task("END", 1, ["LONG", "SHORT", "OTHER"]),
                resources=[{"id": "R1", "capacity_pct": 100}])
    result = level(data)
    assert result["excess_after"] < result["excess_before"] and result["finish"] == schedule(data)["finish"]
    assert result["moves"] and "start_no_earlier" not in data["tasks"][2]


def test_build_packs_every_skill(tmp_path):
    subprocess.run([sys.executable, str(REPO / "scripts" / "build.py"), "--out", str(tmp_path)], check=True, capture_output=True)
    names = zipfile.ZipFile(tmp_path / "automation-project-management-plugin.zip").namelist()
    assert {".claude-plugin/plugin.json", "plugin.json", ".antigravity-plugin/plugin.json",
            "engine/automation-project-management/scripts/pm.py", "methodologies/cpm/scripts/cpm.py",
            "industries/mining/profile.json"} <= set(names)
    assert sum(n.startswith("skills/") and n.endswith("/SKILL.md") for n in names) == 59
    assert not [n for n in names if "__pycache__" in n]
    assert json.load(open(REPO / ".claude-plugin" / "plugin.json", encoding="utf-8"))["version"]
    npm = [f.rstrip("/") for f in json.load(open(REPO / "package.json", encoding="utf-8"))["files"]] + ["README.md", "LICENSE"]
    links = re.findall(r"\]\(([^)#:]+)\)", (REPO / "README.md").read_text(encoding="utf-8"))
    assert links
    for link in links:
        link = link.removeprefix("./").rstrip("/")
        assert link in names or any(n.startswith(link + "/") for n in names), f"not in the ZIP: {link}"
        assert any(link == f or link.startswith(f + "/") for f in npm), f"not in the npm package: {link}"
