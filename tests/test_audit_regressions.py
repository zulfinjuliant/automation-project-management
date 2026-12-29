"""One test per defect found in the 3.2.0 audit."""
import copy
import json
import os
import subprocess
import sys

import pytest

import pm
from conftest import ROOT, codes, make, task
from manage_project import progress
from pm_common import ProjectError, leaves, load, save

PM = os.path.join(ROOT, "scripts", "pm.py")


def cli(folder, *args, **env):
    return subprocess.run([sys.executable, "-B", PM, *args], cwd=folder, capture_output=True,
                          env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", **env})


def write(folder, data, name="p.json"):
    (folder / name).write_text(json.dumps(data), encoding="utf-8")
    return name


def open_task(data):
    return next(t for t in leaves(data) if t.get("type") != "milestone" and (t.get("progress") or 0) < 100)


def test_spend_with_no_earned_value_is_reported_not_a_crash(demo, tmp_path):
    for t in leaves(demo):
        t.update(progress=0, actual_cost=None, actual_start=None, actual_finish=None, status="Not Started")
    open_task(demo)["actual_cost"] = 500
    from analyze_risks import analyze
    warning = next(w for w in analyze(demo)["warnings"] if w["kind"] == "Budget overrun risk")
    assert "EAC not available" in warning["evidence"]


def test_scenario_text_with_no_planned_value(demo):
    from simulate_scenario import markdown, simulate
    demo["project"]["status_date"] = demo["project"]["start_date"]
    for t in leaves(demo):
        t.update(progress=0, actual_cost=None, actual_start=None, actual_finish=None)
    for b in demo["baseline"]["tasks"].values():
        b["start"], b["finish"] = "2030-01-07", "2030-01-08"
    result = simulate(demo, {"id": "s", "name": "s", "actual_cost_over_planned_pct": 10, "changes": []})
    assert "CPI not available" in markdown(result)


def test_fast_track_keeps_the_lag_that_was_already_there():
    from optimize import compress
    data = make(task("1", 8), task("2", 4, [{"id": "1", "type": "FS", "lag": 5}]))
    fast = [o for o in compress(data)["options"] if o["kind"] == "fast-track"]
    assert [o["days_saved"] for o in fast] == [2]


def test_project_text_is_never_a_formula_in_excel(demo, tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    from generate_reports import export
    open_task(demo)["name"] = '=HYPERLINK("http://x","y")'
    demo["raci"][open_task(demo)["id"]] = {"=1+1": "R"}
    made, _ = export(demo, str(tmp_path), [], ["xlsx"])
    cells = [c for ws in openpyxl.load_workbook(made[0]) for row in ws.iter_rows() for c in row]
    bad = [c.value for c in cells if c.data_type == "f" and ("HYPERLINK" in c.value or c.value == "=1+1")]
    assert not bad
    assert any(c.data_type == "f" and c.value.startswith("=SUM(Budget!") for c in cells)


def test_control_characters_do_not_break_excel(demo, tmp_path):
    pytest.importorskip("openpyxl")
    from generate_reports import export
    open_task(demo)["name"] = "Pour\x0bslab"
    made, _ = export(demo, str(tmp_path), [], ["xlsx"])
    assert made


def test_unknown_report_format_is_refused(demo, tmp_path):
    from generate_reports import export
    with pytest.raises(ProjectError, match="pfd"):
        export(demo, str(tmp_path), ["charter"], ["md", "pfd"])
    made, _ = export(demo, str(tmp_path), ["charter"], ["md", " json "])
    assert any(f.endswith(".json") for f in made)


def test_planner_does_not_create_a_file_nothing_can_open(tmp_path):
    with pytest.raises(ProjectError, match="file name"):
        pm.main(["project-planner", "--industry", "construction", "--id", "PRJ/01", "--name", "x",
                 "--start", "2026-01-05", "--save", str(tmp_path / "p.json")])
    assert not (tmp_path / "p.json").exists()


def test_a_project_without_tasks_is_not_ready_to_close(tmp_path):
    name = write(tmp_path, {"project": {"id": "F", "name": "F"}})
    run = cli(tmp_path, "project-closure", name, "--format", "md")
    assert run.returncode == 1 and b"NOT ready" in run.stdout
    report = next((tmp_path / "out").glob("*Closure*.md")).read_text(encoding="utf-8")
    assert "NOT ready to close" in report


@pytest.mark.parametrize("csv_bytes", [None, b"id,name,duration\n1,Caf\xe9,2\n"], ids=["missing", "not-utf8"])
def test_unreadable_files_give_a_message_and_exit_2(tmp_path, csv_bytes):
    if csv_bytes:
        (tmp_path / "t.csv").write_bytes(csv_bytes)
    run = cli(tmp_path, "project-planner", "--csv", "t.csv", "--id", "G", "--name", "G", "--start", "2026-01-05",
              "--save", "g.json")
    assert run.returncode == 2 and run.stderr.startswith(b"ERROR:") and b"Traceback" not in run.stderr


def test_console_that_cannot_show_a_character_does_not_stop_the_command(demo, tmp_path):
    demo["risks"][0]["description"] = "Load \u2264 limit"
    run = cli(tmp_path, "risk-register", write(tmp_path, demo), PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    assert run.returncode == 0, run.stderr
    assert list((tmp_path / "out").glob("*Risk_Register.csv"))


@pytest.mark.parametrize("bad", [{"cost": float("nan")}, {"name": "\ud800"}], ids=["nan", "surrogate"])
def test_a_failed_save_leaves_the_old_file_whole(tmp_path, bad):
    path = tmp_path / "p.json"
    save(path, {"project": {"id": "A"}, "keep": "me"})
    before = path.read_bytes()
    with pytest.raises(ProjectError, match="not written"):
        save(path, {"project": {"id": "A"}, **bad})
    assert path.read_bytes() == before and os.listdir(tmp_path) == ["p.json"]


def test_an_unchanged_figure_does_not_clear_a_block():
    data = make(task("1", 4, progress=40, status="Blocked", actual_start="2026-03-02"))
    progress(data, "1", 40, "x", "2026-03-03")
    assert data["tasks"][0]["status"] == "Blocked"
    progress(data, "1", 60, "x", "2026-03-04")
    assert data["tasks"][0]["status"] == "In Progress"


def test_finish_before_start_is_refused_at_entry():
    data = make(task("1", 4, progress=40, actual_start="2026-03-05"))
    before = copy.deepcopy(data)
    with pytest.raises(ProjectError, match="before the actual start"):
        progress(data, "1", 100, "x", "2026-03-02")
    assert data == before


@pytest.mark.parametrize("value", ["2026-03-04T99", "04/03/2026", 20260304])
def test_validator_rejects_a_malformed_actual_date(value):
    data = make(task("1", 2, progress=100, actual_start="2026-03-02", actual_finish=value))
    data["project"]["status_date"] = "2026-03-06"
    assert "invalid-date" in codes(data)


def test_change_detection_does_not_compare_two_projects(demo, tmp_path):
    from automate import run
    run(demo, str(tmp_path))
    other = copy.deepcopy(demo)
    other["project"]["id"] = "OTHER"
    assert run(other, str(tmp_path))["changes"] == ["First automation run: nothing to compare with."]
    assert run(other, str(tmp_path))["changes"] == ["No change since the last run."]


def test_owners_differing_only_in_punctuation_each_keep_a_draft(demo, tmp_path):
    from automate import run
    for owner, issue in (("Q A", "ISS-90"), ("Q_A", "ISS-91"), ("q a", "ISS-92")):
        demo["resources"].append({"id": owner, "name": owner, "capacity_pct": 100})
        demo["issues"].append({"id": issue, "description": issue, "owner": owner, "due_date": "2000-01-03"})
    inbox = tmp_path / "notifications"
    for _ in range(2):  # the second run also clears the first run's drafts
        run(demo, str(tmp_path))
        text = "".join(p.read_text(encoding="utf-8") for p in inbox.iterdir())
        assert all(i in text for i in ("ISS-90", "ISS-91", "ISS-92"))
    demo["issues"] = []
    run(demo, str(tmp_path))
    assert not [p.name for p in inbox.iterdir() if p.name.lower().startswith(("q_a", "q a"))]


@pytest.mark.parametrize("value", ["20260101", "2026-W10-1"])
def test_only_yyyy_mm_dd_is_a_date(value):
    """Dates are compared as text, so any other ISO spelling gives wrong late and overdue answers."""
    from pm_common import parse_date
    with pytest.raises(ProjectError, match="YYYY-MM-DD"):
        parse_date(value)


@pytest.mark.parametrize("key,field", [("issues", "due_date"), ("dependencies", "required_date"),
                                       ("assumptions", "due_date")])
def test_validator_rejects_a_malformed_record_date(key, field):
    data = make(task("1", 2))
    data[key] = [{"id": "X-1", "owner": "R1", field: "01/02/2027"}]
    assert "invalid-date" in codes(data)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -1.0])
def test_impossible_cost_is_refused_before_anything_changes(value):
    from authoring import add_change_request
    data = make(task("1", 2))
    before = copy.deepcopy(data)
    with pytest.raises(ProjectError):
        progress(data, "1", 50, "x", "2026-03-02", value)
    with pytest.raises(ProjectError):
        add_change_request(data, "more", "x", cost=value)
    assert data == before


def test_update_errors_end_with_one_full_stop(tmp_path):
    name = write(tmp_path, make(task("1", 2)))
    run = cli(tmp_path, "project-execution", name, "--task", "1", "--percent", "200", "--date", "2026-03-02",
              "--by", "x", "--save", "out.json")
    assert run.returncode == 2 and b".." not in run.stderr


def test_progress_analysis_without_budgets(demo, tmp_path):
    demo.pop("budget", None)
    for t in leaves(demo):
        t.pop("budget", None)
    run = cli(tmp_path, "progress-analyzer", write(tmp_path, demo))
    assert run.returncode == 0 and b"Traceback" not in run.stderr


def test_gantt_without_a_start_date_says_what_is_missing(tmp_path):
    run = cli(tmp_path, "gantt-chart", write(tmp_path, {"project": {"id": "B", "name": "Bare"}}))
    assert run.returncode == 2 and run.stderr.startswith(b"ERROR:")
