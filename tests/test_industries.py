import pytest

from calculate_cpm import schedule
from generate_reports import build as report, to_markdown
from industry import checklist, kpis, load_profiles, profile_of
from new_project import build
from pm_common import ProjectError, load, save
from validate_project_data import validate


@pytest.mark.parametrize("industry", list(load_profiles()))
@pytest.mark.parametrize("lang", ["en", "id"])
def test_profile_makes_a_clean_project(industry, lang, tmp_path):
    save(tmp_path / "p.json", build(industry, "X-1", "X", "2027-01-04", lang))
    data = load(tmp_path / "p.json")
    assert validate(data) == []
    plan = schedule(data)
    assert plan["reliable"] and plan["critical_path"]
    assert "budget" not in data and "end_date" not in data["project"] and data["risks"] == []


def test_the_25_fields_make_26_profiles():
    profiles = load_profiles()
    assert len(profiles) == 26 and {"construction", "civil-engineering"} <= set(profiles)
    assert not {"it", "ict", "telecom", "noc", "software"} & set(profiles)


def test_parallel_tasks_share_a_start_and_the_network_keeps_one():
    t = schedule(build("construction", "X", "X", "2027-01-04"))["tasks"]
    assert t["1.0"]["es"] == 0 and t["1.1"]["es"] == t["1.2"]["es"] == 0
    assert t["1.3"]["es"] == max(t["1.1"]["ef"], t["1.2"]["ef"])


@pytest.mark.parametrize("industry", list(load_profiles()))
def test_kpis_and_checklist(industry):
    profile = profile_of(industry)
    assert all(r["value"] is None for r in kpis(profile, []))
    first = profile["kpis"][0]
    row = kpis(profile, [f"{first['key']}=3/4"])[0]
    assert row["value"] == pytest.approx(3 * first["factor"] / 4)
    for lang in ("en", "id"):
        assert all(item[lang] in checklist(profile, lang) for item in profile["risks"] + profile["checks"])


def test_kpi_input_is_checked():
    profile = profile_of("construction")
    for bad in (["nope=1/2"], ["rework=1"], ["rework=a/b"]):
        with pytest.raises(ProjectError):
            kpis(profile, bad)


def test_bad_input():
    for args in (("nope", "2027-01-04"), ("retail-ecommerce", ""), ("retail-ecommerce", "04/01/2027")):
        with pytest.raises(ProjectError):
            build(args[0], "X", "X", args[1])


def test_indonesian_report_labels_but_not_user_text():
    data = build("business-management", "X", "Open High Plan", "2027-01-04", "id")
    text = to_markdown(report(data, "pmp", "id"))
    assert "| Bidang | Nilai |" in text and "PERLU DIKONFIRMASI" in text and "Open High Plan" in text
    assert "Suggested risk to assess" in text


def test_dashboard_and_forecast_before_the_project_starts():
    from generate_dashboard import page
    data = build("events-entertainment", "X", "X", "2027-01-05")  # Tuesday, so the day before is a working day
    html = page([data])
    assert "Gray - Not Started" in html and "no status date" in html
    data["project"]["status_date"] = "2027-01-04"
    assert schedule(data, forecast=True)["tasks"]["1.1"]["es"] == 0
    data["tasks"][1]["progress"] = 10
    del data["project"]["status_date"]
    with pytest.raises(ProjectError):
        page([data])
