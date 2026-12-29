"""The automation run: validate, analyse, compare with the last run, list actions, draft messages, write outputs.

It never edits the project file, approves anything or sends anything.
"""
import json
import os
import re
from datetime import timedelta

from analyze_risks import CLOSED, analyze, health
from calculate_cpm import schedule
import i18n
from industry import kpis, latest_kpis, load_profiles
from generate_dashboard import export as dashboard
from generate_gantt import export as gantt
from generate_reports import export as reports
from pm_common import ProjectError, leaves, parse_date, save, write_csv
from validate_project_data import validate

CADENCE = {"daily": ["daily"], "weekly": ["weekly", "executive"], "monthly": ["monthly", "financial", "risk"]}
STATE = "automation-state.json"
UPDATE_FIELDS = ["task", "percent", "date", "actual_cost", "by", "name", "owner", "planned_finish"]


def safe_name(text):
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in str(text)) or "unassigned"


def file_names(keys):
    """key -> safe file name, never shared: two ids may differ only in punctuation or case."""
    names, taken = {}, set()
    for key in keys:
        name = safe_name(key)
        while name.lower() in taken:
            name += "_2"
        taken.add(name.lower())
        names[key] = name
    return names


def active_tasks(data, plan, today, days):
    """Unfinished activities that are under way, or planned to start within the next `days` days.

    `plan` is the network plan: a forecast would push a late start past today and hide it.
    """
    horizon = (parse_date(today) + timedelta(days)).isoformat()
    return [t for t in leaves(data)
            if (t.get("progress") or 0) < 100 and (t.get("actual_start") or plan["tasks"][t["id"]]["start"] <= horizon)]


def reason(text, lang):
    if lang == "id":
        for pattern, replacement in i18n.REASONS:
            text = re.sub(pattern, replacement, text)
    return text


def kind_of(text, lang):
    """'Blocked task 3.3' with the kind translated."""
    if lang == "id":
        for english, local in i18n.KINDS.items():
            if text.startswith(english + " "):
                return local + text[len(english):]
    return text


def kpi_lines(data, lang):
    log = data.get("kpi_log")
    profile = load_profiles().get(data["project"].get("industry")) if log else None
    if not profile:
        return []
    out = []
    for r in kpis(profile, latest_kpis(data, profile), lang):
        if r["value"] is not None:
            out.append(f"- {r['name']}: {r['value']:,.2f} {r['unit']}")
    return out


def actions(data, a, findings, lang="en"):
    """One entry per thing a person has to do, with the person to do it."""
    owner_of = {t["id"]: t.get("owner") for t in leaves(data)}
    pm = data["project"].get("manager") or "PM"
    today, out = a["status_date"], []
    ids = {r.get("name"): r["id"] for r in data["resources"]}  # one person, one draft, whether named or by id

    def add(owner, kind, item, text, due=None):
        out.append({"owner": ids.get(owner or pm, owner or pm), "kind": kind, "item": item, "text": text, "due": due})

    for w in a["warnings"]:
        local = i18n.WARNINGS.get(w["kind"]) if lang == "id" else None
        text = local.format(**w["values"]) if local else f"{w['explanation']} {w['action']}"
        add(owner_of.get(w["item"]), w["kind"], w["item"], text)
    for t in active_tasks(data, a["plan"], today, days=7):
        start = a["plan"]["tasks"][t["id"]]["start"]
        if not t.get("progress") and not t.get("actual_start"):
            kind = "Confirm start" if start <= today else "Starts soon"
            add(t.get("owner"), kind, t["id"], i18n.RUN[lang]["planned"].format(t.get("name"), start), start)
    for i in a["overdue_issues"]:
        add(i.get("owner"), "Overdue issue", i["id"], i.get("description"), i.get("due_date"))
    for x in data.get("action_items", []):
        if x.get("status") not in CLOSED and x.get("due_date") and x["due_date"] < today:
            add(x.get("owner"), "Overdue action", x.get("id"), x.get("description"), x["due_date"])
    for d in a["critical_dependencies"]:
        add(d.get("owner"), "Dependency due", d["id"], d.get("description"), d.get("required_date"))
    for c in data["change_requests"]:
        if c.get("status") in ("Submitted", "Under Review"):
            add(c.get("approval_owner"), "Decision needed", c["id"], c.get("description"))
    for f in findings:
        if f["code"] in i18n.GAPS:
            add(pm, "Data gap", f["code"], f"{i18n.GAPS[f['code']]}: {f['message']}" if lang == "id" else f["message"])
    return out


def changes(previous, current, lang="en"):
    words = i18n.RUN[lang]
    if not previous:
        return [words["first"]]
    out = []
    for key, label in (("health", "Health"), ("finish", "Forecast finish"), ("SPI", "SPI"), ("CPI", "CPI")):
        if previous.get(key) != current.get(key):
            out.append(f"{words.get(label, label)}: {previous.get(key)} -> {current.get(key)}")
    old, new = set(previous.get("open", [])), set(current["open"])
    out += [f"{words['New']}: {kind_of(x, lang)}" for x in sorted(new - old)]
    out += [f"{words['Cleared']}: {kind_of(x, lang)}" for x in sorted(old - new)]
    return out or [words["same"]]


def write(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def read_state(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def run(data, out, cadence="weekly", formats=("md",), as_of=None, lang=None):
    """Run the whole cycle for one project into the folder `out` and return the summary.

    summary['status'] is 'ok' or 'blocked' (input errors; only the findings are written).
    """
    if cadence not in CADENCE:
        raise ProjectError(f"Unknown cadence '{cadence}'. Choose from: {', '.join(CADENCE)}")
    if as_of:
        parse_date(as_of, "--as-of")
        data = dict(data, project=dict(data["project"], status_date=as_of))
    os.makedirs(out, exist_ok=True)
    p = data["project"]
    lang = lang or p.get("language", "en")
    lang = lang if lang in i18n.RUN else "en"
    words = i18n.RUN[lang]
    findings = validate(data)
    errors = [f["message"] for f in findings if f["level"] == "error"]
    if errors:
        summary = {"project": p.get("id"), "status": "blocked", "errors": errors}
        save(os.path.join(out, "summary.json"), summary)
        write(os.path.join(out, "summary.md"),
              [f"# {words['blocked']}: {p.get('name')}", "", words["fix"], ""]
              + [f"- {e}" for e in errors])
        return summary

    a = analyze(data) if p.get("status_date") else None
    h = health(data, a) if a else {"label": "Gray - Not Started", "level": 3, "reasons": ["no status date"]}
    perf = (a or {}).get("performance") or {}
    current = {"project": p.get("id"), "status_date": p.get("status_date"), "health": h["label"], "level": h["level"],
               "finish": (a["forecast"] if a else schedule(data))["finish"],
               "SPI": None if perf.get("SPI") is None else round(perf["SPI"], 2),
               "CPI": None if perf.get("CPI") is None else round(perf["CPI"], 2)}
    todo = actions(data, a, findings, lang) if a else []
    current["open"] = sorted({f"{x['kind']} {x['item']}" for x in todo})
    state_path = os.path.join(out, STATE)
    previous = read_state(state_path)

    made, skipped = reports(data, os.path.join(out, "reports"), CADENCE[cadence], list(formats), lang)
    g_made, g_skipped = gantt(data, os.path.join(out, "gantt"))
    made += g_made + [dashboard([data], os.path.join(out, "dashboard"))]
    skipped += g_skipped

    names = {r["id"]: r.get("name", r["id"]) for r in data["resources"]}
    banner = [f"> {p['data_label']}", ""] if p.get("data_label") else []
    inbox = os.path.join(out, "notifications")
    os.makedirs(inbox, exist_ok=True)
    for old in file_names((previous or {}).get("drafts", [])).values():
        stale = os.path.join(inbox, old + ".md")
        if os.path.exists(stale):
            os.remove(stale)
    current["drafts"] = sorted({str(x["owner"]) for x in todo})
    for owner, name in file_names(current["drafts"]).items():
        mine = [x for x in todo if str(x["owner"]) == owner]
        write(os.path.join(inbox, name + ".md"),
              [f"# {p.get('name')}: {words['for']} {names.get(owner, owner)}", ""] + banner
              + [words["draft"].format(a["status_date"]), ""]
              + [f"- **{kind_of(x['kind'] + ' ', lang).strip()}** {x['item']}: {x['text']}"
                 + (f" ({words['due']} {x['due']})" if x["due"] else "") for x in mine])

    if a:
        write_csv(os.path.join(out, "progress-updates.csv"),
                  [{"task": t["id"], "name": t.get("name"), "owner": t.get("owner"),
                    "planned_finish": a["plan"]["tasks"][t["id"]]["finish"]}
                   for t in active_tasks(data, a["plan"], a["status_date"], days=0)], UPDATE_FIELDS)

    if previous and previous.get("project", p.get("id")) != p.get("id"):
        previous = None  # another project used this folder; comparing the two would be noise
    summary = {"project": p.get("id"), "status": "ok", "status_date": p.get("status_date"), "health": h,
               "finish": current["finish"], "changes": changes(previous, current, lang), "actions": todo,
               "files": made, "skipped": skipped}
    shown = {k: words["na"] if current[k] is None else current[k] for k in ("SPI", "CPI")}
    label = i18n.HEALTH.get(h["label"], h["label"]) if lang == "id" else h["label"]
    lines = [f"# {words['title']}: {p.get('name')}", ""] + banner + [
        words["line"].format(p.get("status_date") or words["not set"], current["finish"], shown["SPI"], shown["CPI"]), "",
        f"**{label}**: {'; '.join(reason(x, lang) for x in h['reasons'])}", "", f"## {words['changes']}", ""]
    lines += [f"- {x}" for x in summary["changes"]]
    lines += ["", f"## {words['actions']} ({len(todo)})", ""]
    lines += [f"- {names.get(x['owner'], x['owner'])}: {kind_of(x['kind'] + ' ', lang)}{x['item']}. {x['text']}"
              for x in todo] or [f"- {words['none']}"]
    measured = kpi_lines(data, lang)
    if measured:
        lines += ["", f"## {words['kpis']}", ""] + measured
    if skipped:
        lines += ["", f"## {words['skipped']}", ""] + [f"- {x}" for x in skipped]
    write(os.path.join(out, "summary.md"), lines)
    save(os.path.join(out, "summary.json"), summary)
    save(state_path, current)
    return summary
