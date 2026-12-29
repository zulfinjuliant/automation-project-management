"""Expected values below were worked by hand, independently of the code."""
import copy

import pytest

import methods
import optimize
from conftest import make, task
from manage_project import set_baseline
from pm_common import ProjectError


def chain():
    """Mon 2026-03-02: A lasts 10 working days, then B lasts 6."""
    return make(task("S", 0, type="milestone"), task("A", 10, ["S"]), task("B", 6, ["A"]))


def test_six_sigma_and_capability():
    r = methods.six_sigma(27, 500, 6)
    assert r["dpmo"] == 9000 and r["sigma_level"] == pytest.approx(3.87, abs=0.01)
    r = methods.capability([9, 10, 11], 4, 16)  # mean 10, sample deviation 1
    assert (r["pp"], r["ppk"]) == (2, 2)
    for bad in ((-1, 5, 1), (6, 5, 1), (1, 0, 1)):
        with pytest.raises(ProjectError):
            methods.six_sigma(*bad)
    with pytest.raises(ProjectError):
        methods.capability([1, 1], 0, 2)


def test_lean_flow_efficiency_and_takt():
    r = methods.lean([("a", 4, 6), ("b", 14, 0)], available=480, demand=40)  # takt 12
    assert (r["lead_time"], r["efficiency_pct"], r["bottleneck"], r["longest_wait"]) == (24, 75, "b", "a")
    assert r["over_takt"] == ["b"]
    for bad in ([], [("a", -1, 0)], [("a", 0, 0)]):
        with pytest.raises(ProjectError):
            methods.lean(bad)


def test_critical_chain_buffer():
    r = methods.critical_chain(chain())
    # halves are 5 and 3 days; 8 days removed, so a 4 day buffer after an 8 day aggressive plan
    assert (r["aggressive_finish"], r["buffer_days"], r["commit_date"]) == ("2026-03-11", 4, "2026-03-17")


def test_prince2_flags_the_stages_outside_tolerance(demo):
    flagged = {r["stage"]: r["exception"] for r in methods.prince2(demo)}
    assert flagged["Substructure"] == ["time"] and flagged["Superstructure"] == ["cost"]
    assert flagged["Preconstruction"] == []
    with pytest.raises(ProjectError, match="baseline"):
        methods.prince2(chain())


def test_waterfall_reports_early_starts():
    data = make({"id": "1", "type": "summary", "name": "One"}, task("1.1"),
                {"id": "2", "type": "summary", "name": "Two"}, task("2.1", preds=["1.1"], progress=10))
    gates = methods.waterfall(data)
    assert gates[0]["complete"] is False and gates[1]["early"] == ["2.1"]


def test_kanban_limit_and_cycle_time():
    data = make(task("A", progress=50), task("B", progress=10),
                task("C", progress=100, actual_start="2026-03-02", actual_finish="2026-03-06"))
    r = methods.kanban(data, wip_limit=1)
    assert r["over_limit"] == ["R1"] and r["average_cycle_days"] == 5 and r["throughput_per_week"] == 1


def test_compression_options_leave_the_project_alone():
    data = chain()
    before = copy.deepcopy(data)
    options = {(o["kind"], o["task"]): o["days_saved"] for o in optimize.compress(data, max_cut=0.25)["options"]}
    # A can lose 2 of 10 days, B 1 of 6, and B can start 2 days before A ends
    assert options == {("crash", "A"): 2, ("crash", "B"): 1, ("fast-track", "B"): 2}
    assert data == before
    with pytest.raises(ProjectError):
        optimize.compress(data, max_cut=1)


def test_monthly_budget_adds_up(demo):
    rows = optimize.monthly_budget(demo)
    total = sum(t.get("budget") or 0 for t in demo["tasks"])
    assert rows[-1]["cumulative"] == pytest.approx(total, abs=0.05)
    assert [r["month"] for r in rows] == sorted(r["month"] for r in rows)


def test_cost_by_phase_against_contingency(demo):
    r = optimize.cost_by_phase(demo)
    assert sum(p["actual"] for p in r["phases"]) == sum(t.get("actual_cost") or 0 for t in demo["tasks"])
    assert r["covered"] is (r["forecast_overrun"] <= r["contingency"])


def test_baselined_chain_has_no_prince2_exception():
    data = chain()
    data["tasks"] = [{"id": "1", "type": "summary", "name": "One"}] + [
        dict(t, id="1." + t["id"], predecessors=[{"id": "1." + p["id"]} for p in t["predecessors"]]) for t in data["tasks"]]
    set_baseline(data, "Sponsor")
    data["project"]["status_date"] = "2026-03-02"
    assert [r["exception"] for r in methods.prince2(data)] == [[]]
