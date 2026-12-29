"""A wrong value in a hand-edited file or on the command line gives a message, never a traceback."""
import copy
import json
import os
import subprocess
import sys

import pytest

import pm
from conftest import DEMO, ROOT, make, task
from pm_common import ProjectError, load

PM = os.path.join(ROOT, "scripts", "pm.py")


def loaded(tmp_path, data):
    path = tmp_path / "p.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return load(path)


def shapes(node, at=(), seen=None):
    """One path to every kind of field; list positions count once."""
    seen = set() if seen is None else seen
    items = node.items() if isinstance(node, dict) else enumerate(node) if isinstance(node, list) else ()
    for key, child in items:
        here = at + (key,)
        shape = tuple("#" if isinstance(k, int) or (i and here[i - 1] in ("raci", "tasks")) else k
                      for i, k in enumerate(here))
        if shape not in seen:
            seen.add(shape)
            yield here
        yield from shapes(child, here, seen)


@pytest.mark.parametrize("wrong", ["abc", 7, None, {"a": 1}, ["abc"]], ids=["text", "number", "null", "object", "list"])
def test_no_wrong_value_in_the_demo_ends_in_a_traceback(tmp_path, wrong):
    with open(DEMO, encoding="utf-8") as f:
        demo = json.load(f)
    path = tmp_path / "p.json"
    for where in shapes(demo):
        data = copy.deepcopy(demo)
        node = data
        for key in where[:-1]:
            node = node[key]
        node[where[-1]] = wrong
        path.write_text(json.dumps(data), encoding="utf-8")
        try:
            pm.main(["project-monitoring", str(path), "--out", str(tmp_path / "out"), "--cadence", "monthly"])
        except ProjectError:
            pass
        except Exception as e:
            pytest.fail(f"{'.'.join(map(str, where))} = {wrong!r}: {type(e).__name__}: {e}")


@pytest.mark.parametrize("change,field", [
    (lambda d: d["tasks"][0].update(predecessors=["1"]), "predecessors"),
    (lambda d: d["tasks"][0].update(actual_cost="500"), "actual_cost"),
    (lambda d: d["tasks"][0].pop("id"), "id"),
    (lambda d: d.update(sprints=[{"status": "Closed"}]), "sprints"),
    (lambda d: d["project"].update(risk_config={"scale": 10 ** 12}), "scale"),
    (lambda d: d.update(snapshots=[{"date": "1 May", "actual_pct": 5}]), "date"),
])
def test_the_message_names_the_field(tmp_path, change, field):
    data = make(task("1", 2))
    change(data)
    with pytest.raises(ProjectError, match=field):
        loaded(tmp_path, data)


def test_null_means_not_given(tmp_path):
    data = make(task("1", 2))
    data["tasks"][0].update(predecessors=None, assignments=None, budget=None)
    data["calendar"]["holidays"] = None
    from calculate_cpm import schedule
    assert schedule(loaded(tmp_path, data))["finish"] == "2026-03-03"


def test_numbers_typed_as_ids_and_labels_keep_working(tmp_path):
    data = make(task("1", 2), task("2", 2, ["1"]))
    data["tasks"][0].update(id=1, priority=2)
    data["tasks"][1].update(predecessors=[{"id": 1}])
    read = loaded(tmp_path, data)
    assert read["tasks"][0]["id"] == "1" and read["tasks"][0]["priority"] == "2"
    assert read["tasks"][1]["predecessors"][0]["id"] == "1"


@pytest.mark.parametrize("command", ["waterfall", "gantt-chart", "project-closure"])
def test_a_task_without_a_name_does_not_stop_a_command(tmp_path, monkeypatch, command):
    with open(DEMO, encoding="utf-8") as f:
        data = json.load(f)
    for row in data["tasks"]:
        del row["name"]
    (tmp_path / "p.json").write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    pm.main([command, "p.json"])


def test_a_scope_written_as_one_line_can_still_be_added_to():
    from authoring import set_charter
    data = make(task("1"))
    data["project"]["scope"] = "Roof"
    set_charter(data, ["scope=Walls"], "x")
    assert data["project"]["scope"] == ["Roof", "Walls"]


def test_closure_gate_and_reports_agree_on_what_is_closed():
    from gates import gates
    data = make(task("1"))
    data["issues"] = [{"id": "I-1", "status": "Validated", "owner": "R1"}]
    assert dict((name, ok) for name, ok, _ in gates(data)["closure"])["No open issues"]


@pytest.mark.parametrize("files,argv", [
    ({"f.csv": 'step,process_time,wait_time\n"' + "x" * 200000 + '",1,2\n'}, ["lean", "--csv", "f.csv"]),
    ({"f.csv": "value\nnan\n5\n"}, ["six-sigma", "--csv", "f.csv", "--lsl", "0", "--usl", "10"]),
    ({}, ["six-sigma", "--csv", "f.csv", "--lsl", "nan", "--usl", "inf"]),
    ({}, ["project-planner", "--industry", "construction", "--id", "N", "--name", "n", "--start", "9999-12-31",
          "--save", "n.json"]),
    ({}, ["project-control", DEMO, "--what-if", "3.1:999999999999999999"]),
], ids=["huge-cell", "nan-measurement", "nan-limit", "year-9999", "huge-delay"])
def test_extreme_input_gives_a_message(tmp_path, files, argv):
    for name, text in files.items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    run = subprocess.run([sys.executable, "-B", PM, *argv], cwd=tmp_path, capture_output=True,
                         env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    assert run.returncode == 2 and b"Traceback" not in run.stderr, run.stderr[-300:]


def test_a_file_that_load_would_refuse_is_never_written(tmp_path):
    from pm_common import save
    data = make(task("1", 2))
    data["tasks"][0]["actual_cost"] = 1e20
    with pytest.raises(ProjectError, match="not written.*actual_cost"):
        save(str(tmp_path / "p.json"), data)
    assert not (tmp_path / "p.json").exists()


def test_a_kpi_figure_must_be_finite():
    from industry import kpis, profile_of
    profile = profile_of("construction")
    with pytest.raises(ProjectError):
        kpis(profile, [profile["kpis"][0]["key"] + "=nan/1"])


def test_unquoted_skill_description_is_read(tmp_path, monkeypatch):
    import eval_triggers
    skill = tmp_path / "core" / "s" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("---\nname: s\ndescription: plain words\n---\n", encoding="utf-8")
    monkeypatch.setattr(eval_triggers, "REPO", tmp_path)
    assert eval_triggers.descriptions() == {"s": "plain words"}
