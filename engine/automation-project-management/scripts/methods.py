"""Methodology calculations. Each function reads a project (or plain numbers) and returns facts, never changes it."""
import copy
import math
from datetime import timedelta
from statistics import NormalDist, mean, stdev

from calculate_cpm import schedule
from level_resources import level
from pm_common import Calendar, ProjectError, leaves, parse_date


def phases(data):
    """[(name, activities)] for each level 1 summary, in WBS order."""
    out = [(t.get("name"), [x for x in leaves(data) if str(x["id"]).startswith(f"{t['id']}.")])
           for t in data["tasks"] if t.get("type") == "summary" and not t.get("parent")]
    out = [(name, work) for name, work in out if work]
    if not out:
        raise ProjectError("The project needs a WBS with phases (summary rows).")
    return out


def pmbok(data):
    """(knowledge area, what was looked for, present) for the ten PMBOK knowledge areas."""
    p, work = data["project"], leaves(data)
    checks = [
        ("Integration", "objectives and approval path", bool(p.get("objectives") and p.get("approvals"))),
        ("Scope", "scope, out of scope and deliverables", bool(p.get("scope") and p.get("out_of_scope"))),
        ("Schedule", "activities with durations and an approved baseline",
         bool(work and (data.get("baseline") or {}).get("approved_by"))),
        ("Cost", "task budgets and contingency", bool(any(t.get("budget") for t in work) and data.get("budget"))),
        ("Quality", "acceptance criteria and quality checks",
         bool(work and all(t.get("acceptance_criteria") for t in work) and data["quality_checks"])),
        ("Resource", "resources and RACI", bool(data["resources"] and data.get("raci"))),
        ("Communications", "communication plan", bool(data.get("communications"))),
        ("Risk", "risks with owners and scores",
         bool(data["risks"] and all(r.get("owner") and r.get("probability") and r.get("impact") for r in data["risks"]))),
        ("Procurement", "vendors and contracts", bool(data["vendors"])),
        ("Stakeholder", "stakeholder register", bool(data.get("stakeholders"))),
    ]
    return checks


def prince2(data, time_tolerance=5, cost_tolerance=10.0):
    """Stage status against tolerances: working days of slip and cost variance in percent."""
    cal = Calendar(data)
    base = (data.get("baseline") or {}).get("tasks")
    if not base:
        raise ProjectError("PRINCE2 tolerances need a baseline.")
    plan = schedule(data, forecast=True)["tasks"]
    out = []
    for name, work in phases(data):
        planned = [base[t["id"]]["finish"] for t in work if t["id"] in base]
        if not planned:
            continue
        forecast = max(plan[t["id"]]["finish"] for t in work)
        slip = cal.index(parse_date(forecast)) - cal.index(parse_date(max(planned)))
        earned = sum((t.get("budget") or 0) * (t.get("progress") or 0) / 100 for t in work)
        spent = sum(t.get("actual_cost") or 0 for t in work)
        variance = 100 * (spent - earned) / earned if earned else None
        breach = [word for word, bad in (("time", slip > time_tolerance),
                                         ("cost", variance is not None and variance > cost_tolerance)) if bad]
        out.append({"stage": name, "baseline_finish": max(planned), "forecast_finish": forecast,
                    "slip_days": slip, "cost_variance_pct": variance, "exception": breach})
    return out


def waterfall(data):
    """Gate status per phase, and work that started before the previous phase was complete."""
    out, previous = [], None
    for name, work in phases(data):
        done = sum(1 for t in work if (t.get("progress") or 0) >= 100)
        started = [t["id"] for t in work
                   if t.get("type") != "milestone" and (t.get("actual_start") or (t.get("progress") or 0) > 0)]
        early = started if previous and not previous["complete"] else []
        previous = {"phase": name, "done": done, "total": len(work), "complete": done == len(work), "early": early}
        out.append(previous)
    return out


def kanban(data, wip_limit=3):
    """Work in progress per owner, cycle times and throughput from actual dates."""
    cal = Calendar(data)
    wip, cycle, finished = {}, [], []
    for t in leaves(data):
        if t.get("type") == "milestone":
            continue
        progress = t.get("progress") or 0
        if progress < 100 and (progress > 0 or t.get("status") in ("In Progress", "Blocked")):
            wip.setdefault(t.get("owner") or "no owner", []).append(t["id"])
        start, end = parse_date(t.get("actual_start"), "actual_start"), parse_date(t.get("actual_finish"), "actual_finish")
        if start and end:
            days = sum(1 for n in range((end - start).days + 1) if cal.is_working(start + timedelta(n)))
            cycle.append((t["id"], days))
            finished.append(end)
    weeks = max((max(finished) - min(finished)).days / 7, 1) if finished else None
    return {"wip": wip, "over_limit": sorted(o for o, items in wip.items() if len(items) > wip_limit),
            "cycle_times": cycle, "average_cycle_days": mean(d for _, d in cycle) if cycle else None,
            "throughput_per_week": len(finished) / weeks if finished else None}


def lean(steps, available=None, demand=None):
    """steps: [(name, process_time, wait_time)] in one time unit. Returns flow efficiency and takt."""
    if not steps:
        raise ProjectError("The value stream is empty.")
    if any(p < 0 or w < 0 for _, p, w in steps):
        raise ProjectError("Process and wait times cannot be negative.")
    process, wait = sum(p for _, p, _ in steps), sum(w for _, _, w in steps)
    if not process + wait:
        raise ProjectError("All times are zero.")
    takt = available / demand if available and demand else None
    return {"process_time": process, "lead_time": process + wait, "efficiency_pct": 100 * process / (process + wait),
            "bottleneck": max(steps, key=lambda s: s[1])[0], "longest_wait": max(steps, key=lambda s: s[2])[0],
            "takt": takt, "over_takt": [n for n, p, _ in steps if takt and p > takt]}


def six_sigma(defects, units, opportunities):
    if units <= 0 or opportunities <= 0 or not 0 <= defects <= units * opportunities:
        raise ProjectError("Need units and opportunities above zero, and defects between 0 and their product.")
    dpmo = 1_000_000 * defects / (units * opportunities)
    good = 1 - dpmo / 1_000_000
    return {"dpmo": dpmo, "yield_pct": 100 * good,
            "sigma_level": NormalDist().inv_cdf(good) + 1.5 if 0 < good < 1 else None}


def capability(values, lsl, usl):
    """Pp and Ppk, which use the overall standard deviation of the sample."""
    if len(values) < 2 or usl <= lsl:
        raise ProjectError("Need at least two values and an upper limit above the lower limit.")
    centre, spread = mean(values), stdev(values)
    if not spread:
        raise ProjectError("All values are equal; capability cannot be calculated.")
    return {"n": len(values), "mean": centre, "stdev": spread, "pp": (usl - lsl) / (6 * spread),
            "ppk": min(usl - centre, centre - lsl) / (3 * spread)}


def critical_chain(data):
    """Cut-and-paste buffers: halve every estimate, keep half of what the chain gave up as project buffer."""
    levelled = level(data)["data"]
    plan = schedule(levelled)
    if not plan["reliable"]:
        raise ProjectError("The dependency network is incomplete, so there is no chain to protect.")
    tasks = {t["id"]: t for t in leaves(levelled)}
    chain = [i for i in plan["critical_path"] if tasks[i].get("type") != "milestone"]
    lean_data = copy.deepcopy(levelled)
    for t in leaves(lean_data):
        if t.get("duration"):
            t["duration"] = math.ceil(t["duration"] / 2)
    short = schedule(lean_data)
    removed = sum(tasks[i]["duration"] - math.ceil(tasks[i]["duration"] / 2) for i in chain)
    buffer = math.ceil(removed / 2)
    cal = Calendar(data)
    commit_index = cal.index(parse_date(short["finish"])) + buffer
    result = {"chain": [(i, tasks[i].get("name"), tasks[i]["duration"], math.ceil(tasks[i]["duration"] / 2))
                        for i in chain],
              "aggressive_finish": short["finish"], "buffer_days": buffer,
              "commit_date": cal.date(commit_index).isoformat(), "planned_finish": plan["finish"], "fever": None}
    if data["project"].get("status_date") and buffer:
        total = sum(tasks[i]["duration"] for i in chain)
        done = sum(tasks[i]["duration"] * (tasks[i].get("progress") or 0) / 100 for i in chain)
        forecast = schedule(data, forecast=True)["finish"]
        used = max(0.0, (cal.index(parse_date(forecast)) - cal.index(parse_date(plan["finish"]))) / buffer)
        zone = "green" if used <= 1 / 3 else "yellow" if used <= 2 / 3 else "red"
        result["fever"] = {"chain_done_pct": 100 * done / total if total else 0, "buffer_used_pct": 100 * used,
                           "zone": zone}
    return result
