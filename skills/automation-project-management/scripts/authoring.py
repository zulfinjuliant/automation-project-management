"""Draft project content: WBS from an outline, RACI, RAID records, change requests.

Everything drafted here is a recommendation until the project manager confirms it.
"""
from manage_project import audit
from pm_common import ProjectError, leaves, number, parse_date
from simulate_scenario import simulate

REGISTERS = {"risk": ("risks", "RSK"), "issue": ("issues", "ISS"),
             "assumption": ("assumptions", "ASM"), "dependency": ("dependencies", "DEP")}


CHARTER_TEXT = ("sponsor", "manager", "end_date", "currency", "business_case")
CHARTER_LISTS = ("objectives", "scope", "out_of_scope", "constraints", "success_criteria")


def set_charter(data, pairs, by):
    """Write charter facts a named person supplied. List fields append, the others replace."""
    changes = []
    for pair in pairs:
        key, sign, value = pair.partition("=")
        value = value.strip()
        if not sign or not value or key not in CHARTER_TEXT + CHARTER_LISTS:
            raise ProjectError(f"--set needs KEY=VALUE with KEY one of: {', '.join(CHARTER_TEXT + CHARTER_LISTS)}")
        if key == "end_date":
            parse_date(value, key)
        changes.append((key, value))
    for key, value in changes:
        if key in CHARTER_LISTS:
            current = data["project"].get(key) or []
            data["project"][key] = ([current] if isinstance(current, str) else current) + [value]
        else:
            data["project"][key] = value
        audit(data, by, "charter", f"{key}: {value}")


def parse_outline(text):
    """Indented lines 'name | working days | owner | predecessors' to WBS tasks.

    A line with indented lines below it is a phase. Without a predecessor field, activities are
    chained in order; '-' means no predecessor; several are separated by ';'.
    """
    lines = []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.expandtabs(2).rstrip()
        if line.strip() and not line.lstrip().startswith("#"):
            lines.append((n, len(line) - len(line.lstrip()), [x.strip() for x in line.strip().split("|")]))
    if not lines:
        raise ProjectError("The outline is empty.")
    tasks, stack, counters, previous = [], [], {}, None
    for i, (n, indent, cells) in enumerate(lines):
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1] if stack else None
        counters[parent] = counters.get(parent, 0) + 1
        tid = f"{parent}.{counters[parent]}" if parent else str(counters[parent])
        stack.append((indent, tid))
        name, days, owner, preds = (cells + ["", "", ""])[:4]
        if not name:
            raise ProjectError(f"Outline line {n}: a name is required.")
        task = {"id": tid, "name": name, "origin": "recommendation"}
        if parent:
            task["parent"] = parent
        if i + 1 < len(lines) and lines[i + 1][1] > indent:
            tasks.append(dict(task, type="summary"))
            continue
        if not days.isdecimal():
            raise ProjectError(f"Outline line {n}: '{name}' needs a whole number of working days.")
        if preds == "-":
            ids = []
        elif preds:
            ids = [x.strip() for x in preds.split(";") if x.strip()]
        else:
            ids = [previous] if previous else []
        task.update(type="task" if int(days) else "milestone", duration=int(days), status="Not Started",
                    progress=0, predecessors=[{"id": x, "type": "FS", "lag": 0} for x in ids])
        if owner:
            task["owner"] = owner
        tasks.append(task)
        previous = tid
    return tasks


def draft_raci(data, overwrite=False):
    """Fill missing RACI rows: assignees are R, the project manager is A, the sponsor is informed.

    Returns the ids of the activities that were drafted. Existing rows are kept unless overwrite is set.
    """
    ids = [r.get("id") for r in data["resources"]]

    def find(exact, *words):
        if exact in ids:
            return exact
        return next((r.get("id") for r in data["resources"]
                     if any(w in str(r.get("role", "")).lower() for w in words)), None)

    manager = data["project"].get("manager")
    pm = manager if manager in ids else find("PM", "project manager", "manajer proyek")
    sponsor = find("SPONSOR", "sponsor")
    raci = data.get("raci") or {}
    data["raci"] = raci
    drafted = []
    for t in leaves(data):
        if raci.get(t["id"]) and not overwrite:
            continue
        doers = [a["resource"] for a in t.get("assignments", []) if a.get("resource")] or [t.get("owner")]
        doers = [d for d in dict.fromkeys(doers) if d]
        if not doers:
            continue
        accountable = pm or t.get("owner") or doers[0]
        row = {d: "R" for d in doers}
        row[accountable] = "RA" if accountable in row else "A"
        if not any("R" in v for v in row.values()):
            row[accountable] = "RA"
        if sponsor and sponsor not in row:
            row[sponsor] = "I"
        raci[t["id"]] = row
        drafted.append(t["id"])
    return drafted


def next_id(records, prefix):
    used = [int(tail) for head, _, tail in (str(r.get("id", "")).rpartition("-") for r in records)
            if head == prefix and tail.isdecimal()]
    return f"{prefix}-{max(used, default=0) + 1:03}"


def add_record(data, kind, fields, actor):
    """Add a RAID record and return its id."""
    key, prefix = REGISTERS[kind]
    if not actor:
        raise ProjectError("--by is required.")
    if not fields.get("description"):
        raise ProjectError("A description is required.")
    record = {k: v for k, v in fields.items() if k != "id"}
    if kind == "risk":
        scale = (data["project"].get("risk_config") or {}).get("scale", 5)
        for name in ("probability", "impact"):
            value = str(record.get(name, ""))
            if not value.isdecimal() or not 1 <= int(value) <= scale:
                raise ProjectError(f"A risk needs {name} from 1 to {scale}.")
            record[name] = int(value)
    for name in ("due_date", "required_date"):
        parse_date(record.get(name), name)
    record = {"id": next_id(data[key], prefix), "status": "Open", **record}
    data[key].append(record)
    audit(data, actor, "raid-add", f"{record['id']}: {record['description']}")
    return record["id"]


def set_record_status(data, record_id, status, actor):
    if not actor:
        raise ProjectError("--by is required.")
    for key, _ in REGISTERS.values():
        for r in data[key]:
            if r.get("id") == record_id:
                audit(data, actor, "raid-status", f"{record_id}: {r.get('status')} -> {status}")
                r["status"] = status
                return
    raise ProjectError(f"RAID record {record_id} not found.")


def add_change_request(data, description, requestor, delays=(), cost=0, justification=None):
    """Log a change request as Submitted, with schedule impact taken from a simulation.

    delays is a list of (task id, extra working days). Nothing in the plan or baseline changes.
    """
    if not description or not requestor:
        raise ProjectError("A change request needs a description and a requestor.")
    if not number(cost) or not 0 <= cost < float("inf"):
        raise ProjectError("Added cost must be a number of zero or more.")
    cr = {"id": next_id(data["change_requests"], "CR"), "description": description, "requestor": requestor,
          "justification": justification, "status": "Submitted",
          "requested_date": data["project"].get("status_date"), "budget_impact": cost or None}
    if delays:
        result = simulate(data, {"id": cr["id"], "name": description,
                                 "changes": [{"task": t, "add_working_days": d} for t, d in delays]})
        cr["schedule_impact"] = (f"finish {result['finish_before']} to {result['finish_after']} "
                                 f"(+{result['project_slip_working_days']} working days)")
        cr["affected_tasks"] = result["affected_tasks"]
    data["change_requests"].append(cr)
    audit(data, requestor, "change-request", f"{cr['id']}: {description}")
    return cr
