"""Schedule compression options and cost breakdowns. Suggestions only; the project is never changed."""
import copy
import math

from calculate_cpm import schedule
from calculate_evm import performance
from methods import phases
from pm_common import Calendar, ProjectError, leaves, parse_date


def compress(data, target=None, max_cut=0.25):
    """Try each critical activity shortened (crash) and each critical link overlapped (fast track)."""
    if not 0 < max_cut < 1:
        raise ProjectError("--max-cut must be between 0 and 1.")
    forecast = bool(data["project"].get("status_date"))
    base = schedule(data, forecast)
    if not base["reliable"]:
        raise ProjectError("The dependency network is incomplete.")
    cal = Calendar(data)
    target = target or data["project"].get("end_date")
    base_index = cal.index(parse_date(base["finish"]))

    def saved(changed):
        return base_index - cal.index(parse_date(schedule(changed, forecast)["finish"]))

    critical = set(base["critical_path"])
    options = []
    for t in leaves(data):
        tid = t["id"]
        if tid not in critical or (t.get("progress") or 0) >= 100 or (t.get("duration") or 0) < 2:
            continue
        cut = max(1, math.floor(t["duration"] * max_cut))
        changed = copy.deepcopy(data)
        next(x for x in leaves(changed) if x["id"] == tid)["duration"] -= cut
        options.append({"kind": "crash", "task": tid, "name": t.get("name"), "days_saved": saved(changed),
                        "detail": f"shorten by {cut} working day(s); needs more resource or less scope"})
        if t.get("progress") or t.get("actual_start"):
            continue
        for link in t.get("predecessors", []):
            before = next((x for x in leaves(data) if x["id"] == link["id"]), None)
            if (link.get("type", "FS") != "FS" or link["id"] not in critical or not before
                    or (before.get("duration") or 0) < 2 or (before.get("progress") or 0) >= 100):
                continue
            overlap = max(1, math.floor(before["duration"] * max_cut))
            changed = copy.deepcopy(data)
            new = next(x for x in leaves(changed) if x["id"] == tid)
            for other in new["predecessors"]:
                if other["id"] == link["id"]:
                    other["type"], other["lag"] = "SS", before["duration"] - overlap + int(other.get("lag", 0))
            options.append({"kind": "fast-track", "task": tid, "name": t.get("name"), "days_saved": saved(changed),
                            "detail": f"start {overlap} day(s) before {link['id']} finishes; adds rework risk"})
    options = sorted((o for o in options if o["days_saved"] > 0), key=lambda o: (-o["days_saved"], o["kind"], o["task"]))
    gap = base_index - cal.index(parse_date(target, "target")) if target else None
    return {"finish": base["finish"], "target": target, "gap_days": gap, "options": options}


def cost_by_phase(data):
    """Budget, earned value, actual cost per phase, worst overruns and what contingency has to cover."""
    rows = []
    for name, work in phases(data):
        budget = sum(t.get("budget") or 0 for t in work)
        earned = sum((t.get("budget") or 0) * (t.get("progress") or 0) / 100 for t in work)
        actual = sum(t.get("actual_cost") or 0 for t in work)
        rows.append({"phase": name, "budget": budget, "earned": earned, "actual": actual, "variance": earned - actual})
    over = [(t["id"], t.get("name"), (t.get("actual_cost") or 0) - (t.get("budget") or 0) * (t.get("progress") or 0) / 100)
            for t in leaves(data)]
    over = sorted((x for x in over if x[2] > 0), key=lambda x: -x[2])[:5]
    perf = performance(data)
    contingency = (data.get("budget") or {}).get("contingency")
    overrun = max(0, -perf["VAC"]) if perf["VAC"] is not None else None
    return {"phases": rows, "top_overruns": over, "contingency": contingency, "forecast_overrun": overrun,
            "covered": None if contingency is None or overrun is None else overrun <= contingency}


def monthly_budget(data):
    """Time-phased budget: each activity's budget spread over its working days, from the baseline if there is one."""
    base = (data.get("baseline") or {}).get("tasks") or schedule(data)["tasks"]
    cal = Calendar(data)
    months, total = {}, 0
    for t in leaves(data):
        amount, when = t.get("budget") or 0, base.get(t["id"])
        if not amount or not when:
            continue
        first, last = cal.index(parse_date(when["start"])), cal.index(parse_date(when["finish"]))
        days = [cal.date(i) for i in range(first, max(first, last) + 1)]
        for day in days:
            key = day.strftime("%Y-%m")
            months[key] = months.get(key, 0) + amount / len(days)
        total += amount
    if not total:
        raise ProjectError("No task has a budget yet.")
    running, rows = 0, []
    for key in sorted(months):
        running += months[key]
        rows.append({"month": key, "planned": round(months[key], 2), "cumulative": round(running, 2)})
    return rows
