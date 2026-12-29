"""Stage gates read from the project file itself, so there is no separate state file to drift from it."""
from analyze_risks import CLOSED
from calculate_cpm import schedule
from pm_common import leaves
from validate_project_data import validate

NEXT = {
    "initiation": ("project-initiation", "project.json --out out", "Ask the sponsor for the missing items. Do not write them yourself."),
    "planning": ("project-planning", 'project.json --baseline-approved-by "NAME" --save project.json',
                 "Show the plan first. A named person approves the baseline."),
    "execution": ("project-monitoring", "project.json --out out",
                  "Collect progress, apply it with project-execution, then run the cycle."),
    "closure": ("project-closure", "project.json --out out", "A named person accepts the deliverables and closes the project."),
}


def gates(data):
    """{stage: [(check, passed, required)]} in lifecycle order."""
    p, work = data["project"], leaves(data)
    tasks = [t for t in work if t.get("type") != "milestone"]
    errors = any(f["level"] == "error" for f in validate(data))
    started = [t for t in tasks if (t.get("progress") or 0) > 0]
    return {
        "initiation": [
            ("No input errors", not errors, True),
            ("Objectives", bool(p.get("objectives")), True),
            ("Scope", bool(p.get("scope")), True),
            ("Sponsor", bool(p.get("sponsor")), True),
            ("Project manager", bool(p.get("manager")), True),
            ("Target end date", bool(p.get("end_date")), False),
        ],
        "planning": [
            ("Dependency network is complete", bool(work) and not errors and schedule(data)["reliable"], True),
            ("Every activity has an owner", bool(tasks) and all(t.get("owner") for t in tasks), True),
            ("Baseline approved by a named person", bool((data.get("baseline") or {}).get("approved_by")), True),
            ("Budget", (data.get("budget") or {}).get("total") is not None, False),
            ("Risks with owner and score", bool(data["risks"]) and all(
                r.get("owner") and r.get("probability") and r.get("impact") for r in data["risks"]), False),
            ("RACI", bool(data.get("raci")), False),
        ],
        "execution": [
            ("Status date", bool(p.get("status_date")), True),
            ("Started activities have an actual start", all(t.get("actual_start") for t in started), True),
            ("Every activity is complete", bool(tasks) and all((t.get("progress") or 0) >= 100 for t in tasks), True),
            ("Actual cost recorded for started work", all(
                t.get("actual_cost") is not None for t in started if t.get("budget")), False),
        ],
        "closure": [
            ("No open issues", all(i.get("status") in CLOSED for i in data["issues"]), True),
            ("Change requests decided", all(
                c.get("status") not in ("Submitted", "Under Review") for c in data["change_requests"]), True),
            ("Lessons recorded", bool(data.get("lessons")), False),
        ],
    }


def current(checks):
    """The first stage with a failing required check; 'closure' once everything required passes."""
    return next((stage for stage, items in checks.items() if any(req and not ok for _, ok, req in items)), "closure")


def blocked(checks, gate):
    """Required checks still failing at or before `gate`."""
    out = []
    for stage, items in checks.items():
        out += [f"{stage}: {name}" for name, ok, req in items if req and not ok]
        if stage == gate:
            return out
    return out


def lines(data):
    checks = gates(data)
    stage = current(checks)
    names = list(checks)
    out = [f"Stage: {stage} (gate {names.index(stage) + 1} of {len(names)})", ""]
    for name, ok, required in checks[stage]:
        out.append(f"{'PASS' if ok else 'FAIL' if required else 'NOTE'}  {name}")
    command, args, advice = NEXT[stage]
    return out + ["", f"Next skill: {command}", f"  python scripts/pm.py {command} {args}", advice]
