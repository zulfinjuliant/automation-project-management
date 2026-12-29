"""Suggest later starts, inside float, that reduce overallocation without moving the finish date."""
import copy

from calculate_cpm import schedule
from pm_common import Calendar, leaves


def excess(data, plan):
    """Total percent-days above capacity, over all resources."""
    used = {}
    for t in leaves(data):
        s = plan["tasks"][t["id"]]
        for a in t.get("assignments", []):
            for day in range(s["es"], s["ef"]):
                key = (a.get("resource"), day)
                used[key] = used.get(key, 0) + (a.get("allocation") or 0)
    capacity = {r.get("id"): r.get("capacity_pct", 100) for r in data["resources"]}
    return sum(max(0, v - capacity.get(r, v)) for (r, _), v in used.items())


def level(data):
    """Return {'moves', 'excess_before', 'excess_after', 'finish', 'data'}; 'data' is a levelled copy."""
    work = copy.deepcopy(data)
    plan = schedule(work)
    cal, finish = Calendar(work), plan["finish"]
    before = best = excess(work, plan)
    moves = {}
    # shortcut: greedy, one task at a time, not an optimal levelling; use a solver if that is needed
    while best:
        choice = None
        for t in leaves(work):
            info = plan["tasks"][t["id"]]
            if t.get("actual_start") or not t.get("assignments") or info["total_float"] <= 0:
                continue
            original = t.get("start_no_earlier")
            for shift in range(1, info["total_float"] + 1):
                t["start_no_earlier"] = cal.date(info["es"] + shift).isoformat()
                trial = schedule(work)
                score = excess(work, trial)
                if trial["finish"] == finish and score < best:
                    best, choice = score, (t, shift, t["start_no_earlier"])
            if original is None:
                t.pop("start_no_earlier", None)
            else:
                t["start_no_earlier"] = original
        if not choice:
            break
        task, shift, start = choice
        task["start_no_earlier"] = start
        earlier = moves.get(task["id"], {}).get("delay_days", 0)
        moves[task["id"]] = {"task": task["id"], "name": task.get("name"),
                             "delay_days": earlier + shift, "new_start": start}
        plan = schedule(work)
    return {"moves": list(moves.values()), "excess_before": before, "excess_after": best, "finish": finish, "data": work}
