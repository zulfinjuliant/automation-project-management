"""The type of every field the scripts read, checked once when a project file is loaded.

Ranges and record dates are judged by validate_project_data.py. This only stops a wrong type, or a
missing field that everything depends on, from reaching a calculation.
"""
from pm_common import ProjectError, number, parse_date


def _is_date(value):
    try:
        return parse_date(value) is not None
    except ProjectError:
        return False


# a kind is (test, what the message asks for)
TEXT = (lambda v: isinstance(v, str), "text")
NUMBER = (lambda v: number(v) and -1e15 < v < 1e15, "a number")  # also refuses NaN and Infinity
WHOLE = (lambda v: number(v) and -1e15 < v < 1e15 and v == int(v), "a whole number")
INT = (lambda v: isinstance(v, int) and not isinstance(v, bool) and -36500 <= v <= 36500, "a whole number of days")
DAYS = (lambda v: number(v) and -36500 <= v <= 36500, "a number of days up to 36500")
SCALE = (lambda v: isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= 10, "a whole number from 1 to 10")
DATE = (_is_date, "a YYYY-MM-DD date")
TEXTS = (lambda v: isinstance(v, str) or (isinstance(v, list) and all(isinstance(x, str) for x in v)),
         "text or a list of text")
ANY = None


class Map:
    """An object whose keys are data, such as task ids."""

    def __init__(self, value):
        self.value = value


def texts(*names):
    return {name: TEXT for name in names}


def record(*required, **fields):
    return {"!": required, **fields}


PROJECT = record(
    "id", "name",
    **texts("id", "name", "sponsor", "manager", "currency", "language", "data_label", "industry", "project_type",
            "methodology", "business_case", "start_date", "end_date", "status_date", "progress_weighting"),
    **{k: TEXTS for k in ("objectives", "scope", "out_of_scope", "constraints", "success_criteria",
                          "requirements", "approvals")},
    suggested_risks=[TEXT], suggested_kpis=[TEXT], suggested_quality_checks=[TEXT], version=INT,
    risk_config=record(scale=SCALE, high=NUMBER, critical=NUMBER),
    health_thresholds=record(amber_index=NUMBER, red_index=NUMBER))

TASK = record(
    "id",
    **texts("id", "type", "parent", "name", "owner", "status", "priority", "deliverable", "description",
            "acceptance_criteria", "blocker", "actual_start", "actual_finish", "start_no_earlier"),
    duration=DAYS, progress=NUMBER, budget=NUMBER, actual_cost=NUMBER, weight=NUMBER, remaining_duration=INT,
    predecessors=[record("id", id=TEXT, type=TEXT, lag=INT)],
    assignments=[record("resource", resource=TEXT, allocation=NUMBER, planned_hours=NUMBER, actual_hours=NUMBER)],
    required_skills=[TEXT], cost_breakdown=Map(NUMBER))

SECTIONS = {
    "project": PROJECT,
    "tasks": [TASK],
    "resources": [record("id", **texts("id", "name", "role", "department"), skills=[TEXT], capacity_pct=NUMBER)],
    "risks": [record("id", **texts("id", "description", "category", "owner", "status"))],
    "assumptions": [record(**texts("id", "description", "owner", "status", "due_date"))],
    "issues": [record("id", **texts("id", "description", "severity", "owner", "status", "due_date"))],
    "dependencies": [record("id", **texts("id", "description", "owner", "status", "required_date"))],
    "change_requests": [record("id", **texts("id", "description", "requestor", "status", "approval_owner",
                                             "approved_by", "approved_on"), history=[ANY])],
    "vendors": [record("id", **texts("id", "name"), deliveries=[record(due=DATE, forecast=DATE)])],
    "quality_checks": [record()],
    "audit_events": [record()],
    "facts": [record(**texts("field", "origin"), source=record(document=TEXT))],
    "action_items": [record(**texts("id", "status", "owner", "due_date"))],
    "stakeholders": [record()],
    "communications": [record()],
    "lessons": [record()],
    "snapshots": [record("date", "actual_pct", date=DATE, actual_pct=NUMBER)],
    "sprints": [record("id", **texts("id", "status"))],
    "backlog": [record(**texts("id", "sprint", "status"))],
    "scenarios": [record(**texts("id", "name"), assumptions=[TEXT], actions=[TEXT],
                         actual_cost_over_planned_pct=NUMBER,
                         changes=[record(task=TEXT, add_working_days=INT, add_calendar_days=INT, add_cost=NUMBER)])],
    "kpi_log": [record(**texts("key", "date"), numerator=NUMBER, denominator=NUMBER)],
    "milestone_sequence": [TEXT],
    "raci": Map(Map(TEXT)),
    "calendar": record(working_days=[INT], holidays=[TEXT]),
    "budget": record(total=NUMBER, contingency=NUMBER),
    "baseline": record("version", "tasks", version=INT, **texts("approved_by", "approved_on", "digest", "change_request"),
                       tasks=Map(record("start", "finish", start=DATE, finish=DATE, budget=NUMBER))),
    "baseline_history": [record()],
}

# a null in one of these means "use the default", so the key is dropped
DEFAULTED = {"type", "lag", "capacity_pct", "version", "scale", "high", "critical", "amber_index", "red_index",
             "progress_weighting", "currency", "language", "allocation", "planned_hours", "actual_hours",
             "add_working_days", "add_calendar_days", "add_cost"}


def _walk(value, spec, where):
    """Return the value as the scripts expect it, or raise."""
    if spec is ANY:
        return value
    # an id or label typed without quotes is still text
    if spec is TEXT and number(value):
        return str(value)
    if spec is TEXTS and isinstance(value, list):
        value = [str(x) if number(x) else x for x in value]
    if isinstance(spec, list):
        if not isinstance(value, list):
            raise ProjectError(f"{where} must be a list.")
        for n, item in enumerate(value):
            name = item.get("id") if isinstance(item, dict) else None
            value[n] = _walk(item, spec[0], f"{where}[{name if isinstance(name, str) else n + 1}]")
    elif isinstance(spec, (Map, dict)):
        if not isinstance(value, dict):
            raise ProjectError(f"{where} must be an object.")
        if isinstance(spec, Map):
            for key, item in value.items():
                value[key] = _walk(item, spec.value, f"{where}.{key}")
        else:
            for key in spec.get("!", ()):
                if value.get(key) in (None, ""):
                    raise ProjectError(f"{where}.{key} is required.")
            _fields(value, spec, where)
    elif not spec[0](value):
        raise ProjectError(f"{where} must be {spec[1]}, not {value!r:.40}.")
    return value


def _fields(node, spec, where):
    for key, sub in spec.items():
        if key == "!" or key not in node:
            continue
        if node[key] is None:
            if isinstance(sub, (list, dict, Map)) or key in DEFAULTED:
                del node[key]
            elif sub is TEXT:
                node[key] = ""  # get(key, "") would still hand a null to string code
            continue
        node[key] = _walk(node[key], sub, f"{where}.{key}" if where else key)


def check(data):
    """Raise ProjectError naming the first field that has the wrong type."""
    if data.get("baseline") == {}:
        del data["baseline"]
    _fields(data, SECTIONS, "")
    for task in data.get("tasks", []):
        task.setdefault("name", "")  # reports print it
