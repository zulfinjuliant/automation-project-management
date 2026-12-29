import re

import pytest

import automate
import gates
import pm
from calculate_cpm import schedule
from conftest import DEMO, make, task
from industry import load_profiles
from manage_project import progress, set_baseline
from new_project import build
from pm_common import ProjectError, load, save
from validate_project_data import validate

TYPES = [(industry, kind) for industry, p in load_profiles().items() for kind in p["types"]]


def run(*argv):
    return pm.main([str(x) for x in argv]) or 0


def test_every_industry_has_project_types():
    profiles = load_profiles()
    assert all(p["types"] for p in profiles.values()) and len(TYPES) == 107


@pytest.mark.parametrize("industry,kind", TYPES, ids=[f"{i}-{k}" for i, k in TYPES])
def test_every_type_builds_a_clean_project(industry, kind):
    for lang in ("en", "id"):
        data = build(industry, "X-1", "X", "2027-01-04", lang, kind)
        assert validate(data) == [] and schedule(data)["reliable"]
        assert data["project"]["project_type"] == kind and data["project"]["suggested_risks"]
        assert data["risks"] == [] and "budget" not in data


def test_type_from_the_command_line(tmp_path, capsys):
    run("industry", "energy-renewable", "types")
    assert "geothermal" in capsys.readouterr().out
    run("industry", "energy-renewable", "new", "--type", "solar", "--id", "S1", "--name", "Roof",
        "--start", "2027-01-04", "--save", tmp_path / "s.json")
    assert "Assess resource and site" in [t["name"] for t in load(tmp_path / "s.json")["tasks"]]
    with pytest.raises(ProjectError, match="Choose from: solar"):
        build("energy-renewable", "X", "X", "2027-01-04", kind="nuclear")


def test_gates_follow_the_project(tmp_path, capsys):
    data = build("retail-ecommerce", "R1", "Shop", "2027-01-04", kind="store-expansion")
    assert gates.current(gates.gates(data)) == "initiation"
    data["project"].update(objectives=["Open"], scope=["One shop"], sponsor="Director", manager="Lead")
    assert gates.current(gates.gates(data)) == "planning"
    set_baseline(data, "Director")
    assert gates.current(gates.gates(data)) == "execution"
    for t in data["tasks"]:
        if t.get("type") not in ("milestone", "summary"):
            progress(data, t["id"], 100, "Lead", "2027-02-01")
    data["project"]["status_date"] = "2027-02-01"
    assert gates.current(gates.gates(data)) == "closure"
    save(tmp_path / "p.json", data)
    assert run("next", tmp_path / "p.json", "--gate", "closure") == 0


def test_a_failing_gate_stops_a_pipeline(tmp_path, capsys):
    data = build("retail-ecommerce", "R1", "Shop", "2027-01-04")
    save(tmp_path / "p.json", data)
    assert run("next", tmp_path / "p.json", "--gate", "planning") == 1
    out = capsys.readouterr().out
    assert "BLOCKED initiation: Sponsor" in out and "BLOCKED planning: Baseline" in out
    assert run("next", tmp_path / "p.json") == 0
    assert "Next skill: project-initiation" in capsys.readouterr().out


def test_kpi_figures_are_kept_and_reported(tmp_path, capsys):
    data = build("retail-ecommerce", "R1", "Shop", "2027-01-04")
    data["project"]["status_date"] = "2027-01-08"
    save(tmp_path / "p.json", data)
    key = load_profiles()["retail-ecommerce"]["kpis"][0]["key"]
    args = ("industry", "retail-ecommerce", "kpi", "--project", tmp_path / "p.json")
    with pytest.raises(ProjectError, match="--save"):
        run(*args, "--set", f"{key}=1/2")
    run(*args, "--set", f"{key}=1/2", "--save", tmp_path / "p.json")
    run(*args, "--set", f"{key}=3/4", "--date", "2027-01-15", "--save", tmp_path / "p.json")
    stored = load(tmp_path / "p.json")
    assert [e["numerator"] for e in stored["kpi_log"]] == [1.0, 3.0]
    assert automate.kpi_lines(stored, "en")[0].split(": ")[1].startswith("75")
    automate.run(stored, str(tmp_path / "out"))
    assert "## KPIs" in (tmp_path / "out" / "summary.md").read_text(encoding="utf-8")


def test_indonesian_run_has_no_english_sentences(tmp_path):
    data = load(DEMO)
    automate.run(data, str(tmp_path), lang="id")
    texts = [(tmp_path / "summary.md").read_text(encoding="utf-8")]
    texts += [f.read_text(encoding="utf-8") for f in (tmp_path / "notifications").iterdir()]
    english = re.compile(r"\b(Draft, not sent|Status date|actions for|Review|Confirm|planned start|overallocated|"
                         r"forecast finish|working day|Changes since|is behind)\b")
    for text in texts:
        # task and risk names are user text and stay as written
        ours = [line for line in text.splitlines() if not line.startswith("- DEMO")]
        assert not [line for line in ours if english.search(line.split("**")[-1])], text
    assert "Ringkasan otomatisasi" in texts[0] and "## Tindakan" in texts[0]
    assert "Draf, belum dikirim" in texts[1]


def test_indonesian_changes_between_runs(tmp_path):
    data = make(task("A", 2), task("B", 2, ["A"]))
    data["project"].update(status_date="2026-03-02", language="id")
    assert "pertama" in automate.run(data, str(tmp_path))["changes"][0]
    data["tasks"][1]["status"] = "Blocked"
    assert "Baru: Pekerjaan terhambat B" in automate.run(data, str(tmp_path))["changes"]
