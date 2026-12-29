#!/usr/bin/env python3
"""Automation Project Management: every skill's command behind one entry point.

  python pm.py <command> --help

Commands that change a project write it to --save (a new file is safest); reports go to --out.
Exit codes: 0 done, 1 a check failed (errors, exception, not ready, --fail-on reached), 2 bad input.
"""
import argparse
import copy
import csv
import json
import os
import sys
from datetime import date, timedelta

import authoring
import automate
import gates
import methods
import optimize
from agile_metrics import metrics
from analyze_risks import analyze, health, resource_report
from calculate_cpm import schedule
from calculate_evm import evm, performance
from generate_dashboard import export as dashboard
from generate_gantt import export as gantt
from generate_reports import REPORTS, export as reports
from industry import checklist, kpis, latest_kpis, load_profiles, profile_of
from level_resources import level
from manage_project import audit, change_status, import_csv, progress, set_baseline
from new_project import blank, build
from pm_common import ProjectError, finite, leaves, load, number, parse_date, run, save, write_csv
from simulate_scenario import markdown as scenario_markdown, simulate
from validate_project_data import readiness, validate

AUDIENCES = {"team": ["weekly", "schedule"], "management": ["monthly", "financial", "risk"],
             "steering": ["steering", "executive"], "client": ["status", "executive"]}


def out_path(a, name):
    os.makedirs(a.out, exist_ok=True)
    return os.path.join(a.out, name)


def show(made, skipped=()):
    for m in made:
        print("Created", m)
    for s in skipped:
        print("SKIPPED", s)


def write_text(a, name, lines):
    text = "\n".join(lines) + "\n"
    path = out_path(a, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print("Created", path)


def write_table(a, name, rows, fields):
    path = out_path(a, name)
    write_csv(path, rows, fields)
    print("Created", path)


def save_project(a, data):
    if not a.save:
        raise ProjectError("--save FILE is required to keep this change.")
    data["project"]["version"] = data["project"].get("version", 1) + 1
    save(a.save, data)
    print("Wrote", a.save)


def report(a, kinds, formats, data=None):
    data = data or load(a.project)
    show(*reports(data, a.out, kinds, formats.split(","), a.lang or data["project"].get("language", "en")))


def money(value):
    return "not available" if value is None else format(value, ",.0f")


def ratio(value):
    return "not available" if value is None else format(value, ".2f")


def read_csv(path, columns):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = [{k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(f)]
    except FileNotFoundError:
        raise ProjectError(f"File not found: {path}")
    if not rows or not set(columns) <= set(rows[0]):
        raise ProjectError(f"{path} needs the columns {','.join(columns)} and at least one row.")
    return rows


def number_cell(row, key, path):
    try:
        return finite(row[key])
    except ValueError:
        raise ProjectError(f"{path}: '{row[key]}' in column {key} is not a number.")


# Core lifecycle

def project_initiation(a):
    data = load(a.project)
    if a.set:
        if not a.by:
            raise ProjectError("--by is required: name the person who supplied these facts.")
        authoring.set_charter(data, a.set, a.by)
        save_project(a, data)
    findings, ready = validate(data), readiness(data)
    errors = [f for f in findings if f["level"] == "error"]
    lines = [f"# Initiation check: {data['project'].get('name')}", "",
             f"Planning completeness {ready['score']}/100. {ready['note']}", "", "## Missing", ""]
    lines += [f"- {m}" for m in ready["missing"]] or ["- Nothing on the checklist."]
    lines += ["", f"## Findings ({len(errors)} errors, {len(findings) - len(errors)} warnings)", ""]
    lines += [f"- {f['level'].upper()} {f['code']}: {f['message']}" for f in findings] or ["- None."]
    write_text(a, "initiation-check.md", lines)
    report(a, ["charter"], a.format, data)
    return 1 if errors else 0


def schedule_csv(a, data):
    plan = schedule(data)
    for w in plan["warnings"]:
        print("WARNING:", w)
    write_table(a, f"{data['project']['id']}_Schedule.csv", [plan["tasks"][i] for i in plan["order"]],
                ["id", "name", "start", "finish", "duration", "total_float", "critical"])
    print(f"Finish {plan['finish']}")


def project_planning(a):
    data = load(a.project)
    schedule_csv(a, data)
    drafted = authoring.draft_raci(data, False) if a.save else []
    if drafted:
        print(f"Drafted {len(drafted)} RACI row(s). Recommendation: confirm with the team.")
    if a.baseline_approved_by or a.baseline_draft:
        set_baseline(data, a.baseline_approved_by, a.change_request, a.baseline_draft)
    if a.save:
        save_project(a, data)
    elif a.baseline_approved_by or a.baseline_draft:
        raise ProjectError("--save FILE is required to keep the baseline.")


def project_execution(a):
    data = load(a.project)
    if a.csv:
        rows = [(n, r) for n, r in enumerate(read_csv(a.csv, ["task", "percent"]), 2) if r.get("percent")]
        if not rows:
            raise ProjectError(f"{a.csv}: no row has a percent filled in.")
    else:
        if not a.task or a.percent is None:
            raise ProjectError("Give --task and --percent, or --csv FILE.")
        rows = [(None, {"task": a.task, "percent": a.percent, "date": a.date, "actual_cost": a.actual_cost})]
    updated = copy.deepcopy(data)
    for n, r in rows:
        where = f"{a.csv} row {n}: " if n else ""
        try:
            cost = r.get("actual_cost")
            progress(updated, r.get("task"), float(r["percent"]), r.get("by") or a.by,
                     r.get("date") or a.date, None if cost in (None, "") else float(cost))
        except (ValueError, ProjectError) as e:
            raise ProjectError(f"{where}{str(e).rstrip('.')}. Nothing was saved.")
        if not (r.get("date") or a.date):
            raise ProjectError(f"{where}a date is required. Nothing was saved.")
    if a.status_date:
        parse_date(a.status_date, "--status-date")
        updated["project"]["status_date"] = a.status_date
    print(f"Applied {len(rows)} update(s).")
    save_project(a, updated)


def fail_on(a, level_reached):
    threshold = {"never": 99, "amber": 1, "red": 2}[a.fail_on]
    return 1 if level_reached != 3 and level_reached >= threshold else 0


def project_monitoring(a):
    projects = [load(p) for p in a.project]
    ids = [str(d["project"].get("id")) for d in projects]
    if len(set(ids)) != len(ids):
        raise ProjectError("Two project files share a project ID.")
    as_of = date.today().isoformat() if a.as_of == "today" else a.as_of
    code, healthy, folders = 0, [], automate.file_names(ids)
    for data, pid in zip(projects, ids):
        out = a.out if len(projects) == 1 else os.path.join(a.out, folders[pid])
        s = automate.run(data, out, a.cadence, a.format.split(","), as_of, a.lang)
        if s["status"] == "blocked":
            print(f"{pid}: BLOCKED by {len(s['errors'])} input error(s). See {os.path.join(out, 'summary.md')}")
            code = 1
            continue
        healthy.append(data)
        print(f"{pid}: {s['health']['label']}, finish {s['finish']}, {len(s['actions'])} action(s). "
              f"{os.path.join(out, 'summary.md')}")
        for x in s["changes"]:
            print("  ", x)
        code = max(code, fail_on(a, s["health"]["level"]))
    if len(healthy) > 1:
        if as_of:
            healthy = [dict(d, project=dict(d["project"], status_date=as_of)) for d in healthy]
        print("Created", dashboard(healthy, a.out))
    return code


def project_control(a):
    data = load(a.project)
    if a.new:
        delays = []
        for item in a.delay:
            task, _, days = item.partition(":")
            if not days.isdecimal():
                raise ProjectError("--delay needs TASK:WORKING_DAYS, for example 3.1:5")
            delays.append((task, int(days)))
        cr = authoring.add_change_request(data, a.new, a.by, delays, a.cost, a.justification)
        print(f"{cr['id']} Submitted. {cr.get('schedule_impact', 'No schedule change given.')}")
        save_project(a, data)
    elif a.id and a.status:
        change_status(data, a.id, a.status, a.by)
        save_project(a, data)
    elif a.what_if:
        task, _, days = a.what_if.partition(":")
        if not days.isdecimal():
            raise ProjectError("--what-if needs TASK:CALENDAR_DAYS, for example 3.1:14")
        print(scenario_markdown(simulate(data, {"id": "what-if", "name": f"{task} delayed {days} days",
                                                "changes": [{"task": task, "add_calendar_days": int(days)}]}),
                                data["project"].get("currency", "")))
    else:
        for c in data["change_requests"]:
            print(f"{str(c.get('id')):10}{str(c.get('status')):14}{c.get('description')}")


def project_closure(a):
    data = load(a.project)
    open_tasks = [t["id"] for t in leaves(data) if (t.get("progress") or 0) < 100]
    if not leaves(data):
        print("NOT ready to close. No tasks are recorded.")
    else:
        print("NOT ready to close. Incomplete: " + ", ".join(open_tasks) if open_tasks
              else "All tasks recorded complete. Formal sign-off is still required.")
    report(a, ["closure", "lessons"], a.format, data)
    return 1 if open_tasks or not leaves(data) else 0


# Methodologies

def pmbok(a):
    checks = methods.pmbok(load(a.project))
    lines = ["# PMBOK knowledge area coverage", "", "| Area | Looked for | Present |", "|---|---|---|"]
    lines += [f"| {area} | {what} | {'yes' if ok else 'NO'} |" for area, what, ok in checks]
    lines += ["", f"{sum(ok for _, _, ok in checks)} of {len(checks)} areas have data. Presence is not quality."]
    write_text(a, "pmbok-coverage.md", lines)


def prince2(a):
    stages = methods.prince2(load(a.project), a.time_tolerance, a.cost_tolerance)
    lines = [f"# PRINCE2 stage tolerances: time {a.time_tolerance} working days, cost {a.cost_tolerance:.0f}%", "",
             "| Stage | Baseline finish | Forecast finish | Slip | Cost variance | Exception |", "|---|---|---|---|---|---|"]
    for s in stages:
        cost = "not available" if s["cost_variance_pct"] is None else f"{s['cost_variance_pct']:+.1f}%"
        lines.append(f"| {s['stage']} | {s['baseline_finish']} | {s['forecast_finish']} | {s['slip_days']} | {cost} "
                     f"| {', '.join(s['exception']).upper() or 'no'} |")
    write_text(a, "prince2-stages.md", lines)
    return 1 if any(s["exception"] for s in stages) else 0


def backlog_from(a):
    if a.csv:
        rows = read_csv(a.csv, ["id", "points", "sprint", "status"])
        for r in rows:
            r["points"] = number_cell(r, "points", a.csv) if r["points"] else None
        names = sorted({r["sprint"] for r in rows if r["sprint"]})
        closed = {n for n in names if all(r["status"] == "Done" for r in rows if r["sprint"] == n)}
        return {"backlog": rows, "sprints": [{"id": n, "status": "Closed" if n in closed else "Open"} for n in names]}
    if not a.project:
        raise ProjectError("Give a project file with a 'backlog' list, or --csv FILE.")
    return load(a.project)


def agile(a):
    result = metrics(backlog_from(a))
    if not result["total_points"]:
        raise ProjectError("The backlog has no estimated items.")
    print(json.dumps(result, indent=2))


def scrum(a):
    rows = read_csv(a.csv, ["id", "points", "sprint", "status"])
    for r in rows:
        r["points"] = number_cell(r, "points", a.csv) if r["points"] else None
    capacity = a.capacity
    if capacity is None:
        capacity = metrics(backlog_from(a))["velocity_last_3"]
        if capacity is None:
            raise ProjectError("No finished sprint to take velocity from. Give --capacity.")
    chosen, used, skipped = [], 0, []
    for r in (r for r in rows if r["status"] != "Done"):
        if r["points"] is None:
            skipped.append(r["id"])
        elif used + r["points"] <= capacity:
            chosen.append(r)
            used += r["points"]
    write_table(a, "sprint-plan.csv", chosen, ["id", "points", "status"])
    print(f"Capacity {capacity:g}, planned {used:g}: " + (", ".join(r["id"] for r in chosen) or "nothing fits"))
    if skipped:
        print("Not estimated, left out:", ", ".join(skipped))


def kanban(a):
    r = methods.kanban(load(a.project), a.wip_limit)
    print(f"Work in progress (limit {a.wip_limit} per owner):")
    for owner, items in sorted(r["wip"].items()):
        print(f"  {owner:14}{len(items):3}  {', '.join(items)}{'  OVER LIMIT' if owner in r['over_limit'] else ''}")
    days = r["average_cycle_days"]
    print(f"Average cycle time: {'not available' if days is None else f'{days:.1f} working days'}")
    rate = r["throughput_per_week"]
    print(f"Throughput: {'not available' if rate is None else f'{rate:.1f} activities per week'}")
    return 1 if r["over_limit"] else 0


def lean(a):
    rows = read_csv(a.csv, ["step", "process_time", "wait_time"])
    steps = [(r["step"], number_cell(r, "process_time", a.csv), number_cell(r, "wait_time", a.csv)) for r in rows]
    r = methods.lean(steps, a.available, a.demand)
    print(f"Process time {r['process_time']:g}, lead time {r['lead_time']:g}, "
          f"flow efficiency {r['efficiency_pct']:.1f}%")
    print(f"Longest process step: {r['bottleneck']}. Longest wait: {r['longest_wait']}.")
    if r["takt"]:
        print(f"Takt time {r['takt']:g}. Steps over takt: {', '.join(r['over_takt']) or 'none'}")


def six_sigma(a):
    done = False
    if a.defects is not None:
        if a.units is None or a.opportunities is None:
            raise ProjectError("--defects needs --units and --opportunities.")
        r = methods.six_sigma(a.defects, a.units, a.opportunities)
        level_text = "not defined" if r["sigma_level"] is None else f"{r['sigma_level']:.2f}"
        print(f"DPMO {r['dpmo']:,.0f}, yield {r['yield_pct']:.2f}%, sigma level {level_text} (1.5 shift)")
        done = True
    if a.csv:
        if a.lsl is None or a.usl is None:
            raise ProjectError("--csv needs --lsl and --usl.")
        values = [number_cell(r, "value", a.csv) for r in read_csv(a.csv, ["value"])]
        r = methods.capability(values, a.lsl, a.usl)
        print(f"n {r['n']}, mean {r['mean']:.4g}, standard deviation {r['stdev']:.4g}, "
              f"Pp {r['pp']:.2f}, Ppk {r['ppk']:.2f}")
        done = True
    if not done:
        raise ProjectError("Give --defects with --units and --opportunities, or --csv with --lsl and --usl.")


def waterfall(a):
    gates = methods.waterfall(load(a.project))
    for g in gates:
        state = "complete" if g["complete"] else f"{g['done']}/{g['total']} done"
        print(f"{g['phase']:32}{state:14}{'EARLY START: ' + ', '.join(g['early']) if g['early'] else ''}")
    return 1 if any(g["early"] for g in gates) else 0


def cpm(a):
    r = schedule(load(a.project), a.forecast)
    for w in r["warnings"]:
        print("WARNING:", w)
    print(f"Basis: {r['basis']} | finish {r['finish']}")
    if not r["reliable"]:
        return 1
    for i in r["critical_path"]:
        t = r["tasks"][i]
        print(f"{i:10}{t['start']:11}{t['finish']:11}{t['name']}")
    near = [i for i in r["order"] if 0 < r["tasks"][i]["total_float"] <= a.near and not r["tasks"][i]["completed"]]
    if near:
        print(f"Near critical (float 1-{a.near}): " + ", ".join(f"{i} ({r['tasks'][i]['total_float']})" for i in near))


def critical_chain(a):
    r = methods.critical_chain(load(a.project))
    lines = ["# Critical chain (cut-and-paste method)", "",
             "| Activity | Name | Estimate | Aggressive |", "|---|---|---|---|"]
    lines += [f"| {i} | {name} | {safe} | {short} |" for i, name, safe, short in r["chain"]]
    lines += ["", f"- Aggressive finish: {r['aggressive_finish']}",
              f"- Project buffer: {r['buffer_days']} working days",
              f"- Commit date: {r['commit_date']} (planned finish with full estimates: {r['planned_finish']})"]
    if r["fever"]:
        f = r["fever"]
        lines.append(f"- Chain {f['chain_done_pct']:.0f}% done, buffer {f['buffer_used_pct']:.0f}% used: {f['zone']}")
    lines += ["", "Zones are thirds of the buffer. Feeding buffers are not sized."]
    write_text(a, "critical-chain.md", lines)


def earned_value_management(a):
    data = load(a.project)
    perf = performance(data)
    print(f"{'BAC':6}{money(perf['BAC']):>16}")
    for key in ("PV", "EV", "AC", "CV", "SV"):
        print(f"{key:6}{money(perf[key]):>16}")
    for key in ("CPI", "SPI"):
        print(f"{key:6}{ratio(perf[key]):>16}")
    remaining = None if perf["AC"] is None else perf["BAC"] - perf["AC"]
    tcpi = (perf["BAC"] - perf["EV"]) / remaining if remaining and remaining > 0 and perf["EV"] is not None else None
    print(f"{'TCPI':6}{ratio(tcpi):>16}")
    print("Forecasts (projections, not spend):" if perf["BAC"] else "Forecasts: not available without a budget.")
    for method in ("cpi", "atypical", "composite") if perf["BAC"] else ():
        eac = evm(perf["BAC"], perf["PV"], perf["EV"], perf["AC"], method)["EAC"]
        print(f"  EAC {method:10}{money(eac):>16}")
    for w in perf["warnings"]:
        print("WARNING:", w)
    report(a, ["financial"], a.format, data)


# Automation

def project_planner(a):
    if a.list:
        for key, p in load_profiles().items():
            print(f"{key:28}{p['name']['en']} / {p['name']['id']}")
        return
    if not all((a.id, a.name, a.start, a.save)):
        raise ProjectError("--id, --name, --start and --save are required.")
    if os.path.exists(a.save):
        raise ProjectError(f"{a.save} already exists. Choose another name so no project is overwritten.")
    if a.csv:
        data = import_csv(a.csv, a.id, a.name, a.start)
    elif a.outline:
        data = blank({"id": a.id, "name": a.name, "start_date": a.start, "version": 1})
        outline_into(data, a.outline)
    else:
        if not a.industry:
            raise ProjectError("Give --industry, --csv or --outline. --list shows the industries.")
        data = build(a.industry, a.id, a.name, a.start, a.lang or "en", a.type)
    schedule(data)
    save(a.save, data)
    print("Created", a.save)


def outline_into(data, path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            data["tasks"] = authoring.parse_outline(f.read())
    except FileNotFoundError:
        raise ProjectError(f"File not found: {path}")
    data.setdefault("resources", [])
    known = {r.get("id") for r in data["resources"]}
    for owner in sorted({t["owner"] for t in data["tasks"] if t.get("owner")} - known):
        data["resources"].append({"id": owner, "name": owner, "role": owner, "capacity_pct": 100})


def schedule_optimizer(a):
    r = optimize.compress(load(a.project), a.target, a.max_cut)
    gap = "" if r["gap_days"] is None else f", {r['gap_days']:+d} working day(s) against {r['target']}"
    print(f"Finish {r['finish']}{gap}")
    write_table(a, "schedule-options.csv", r["options"], ["kind", "task", "name", "days_saved", "detail"])
    for o in r["options"][:8]:
        print(f"- {o['kind']:11}{o['task']:8}saves {o['days_saved']}: {o['detail']}")
    if not r["options"]:
        print("No single crash or fast-track moves the finish. Combine changes or move the target.")


def risk_analyzer(a):
    data = load(a.project)
    r = analyze(data)
    print(f"Status date {r['status_date']}. {r['method_note']}")
    for w in r["warnings"]:
        print(f"{w['severity']:8}{w['kind']}: {w['item']}. {w['explanation']}")
    for e in r["escalations"]:
        print("ESCALATE:", e)
    report(a, ["risk"], a.format, data)


def budget_analyzer(a):
    r = optimize.cost_by_phase(load(a.project))
    lines = ["# Cost by phase", "", "| Phase | Budget | Earned | Actual | Variance |", "|---|---|---|---|---|"]
    lines += [f"| {p['phase']} | {money(p['budget'])} | {money(p['earned'])} | {money(p['actual'])} | "
              f"{money(p['variance'])} |" for p in r["phases"]]
    lines += ["", "## Largest overruns", ""]
    lines += [f"- {i} {name}: {money(amount)}" for i, name, amount in r["top_overruns"]] or ["- None."]
    verdict = {True: "covers", False: "does NOT cover", None: "cannot be compared with"}[r["covered"]]
    lines += ["", f"Contingency {money(r['contingency'])} {verdict} the forecast overrun "
              f"{money(r['forecast_overrun'])}."]
    write_text(a, "budget-analysis.md", lines)
    return 1 if r["covered"] is False else 0


def resource_optimizer(a):
    data = load(a.project)
    for r in resource_report(data, schedule(data)):
        print(f"{r['id']:10}{str(r['average_utilization_pct']):>7}%  {'; '.join(r['flags']) or 'ok'}")
    if a.level:
        result = level(data)
        print(f"\nOverload {result['excess_before']} to {result['excess_after']} percent-days, "
              f"finish stays {result['finish']}.")
        if result["excess_before"] and not result["moves"]:
            print("No delay within float helps. Add capacity, split work or accept a later finish.")
        for m in result["moves"]:
            print(f"- {m['task']} {m['name']}: start {m['delay_days']} working day(s) later, {m['new_start']}")
        if a.save and result["moves"]:
            audit(result["data"], "resource-optimizer", "level", f"{len(result['moves'])} task(s) delayed within float")
            save_project(a, result["data"])
    report(a, ["resource"], a.format, data)


def progress_analyzer(a):
    data = load(a.project)
    r = analyze(data)
    today = r["status_date"]
    horizon = (parse_date(today) + timedelta(14)).isoformat()
    done = sum(1 for t in leaves(data) if (t.get("progress") or 0) >= 100)
    lines = [f"# Progress at {today}", "", f"{done} of {len(leaves(data))} activities complete.", ""]
    perf = r["performance"]
    if perf and perf["progress"]["actual_pct"] is not None:
        lines += [f"Weighted progress {perf['progress']['actual_pct']:.0f}% against "
                  f"{perf['progress']['planned_pct']:.0f}% planned.", ""]
    lines += ["## Behind plan or blocked", ""]
    lines += [f"- {w['item']}: {w['explanation']}" for w in r["warnings"]
              if w["kind"] in ("Task likely to be delayed", "Blocked task")] or ["- None."]
    lines += ["", "## Slipping against baseline", ""]
    lines += [f"- {d['id']} {d['name']}: {d['forecast_finish']} ({d['slip_working_days']:+d} working days)"
              for d in r["delayed"]] or ["- None."]
    lines += ["", "## Starting in the next 14 days", ""]
    lines += [f"- {t['id']} {t.get('name')}: {r['plan']['tasks'][t['id']]['start']}" for t in leaves(data)
              if today <= r["plan"]["tasks"][t["id"]]["start"] <= horizon and not t.get("progress")] or ["- None."]
    write_text(a, "progress-analysis.md", lines)


def report_generator(a):
    kinds = list(REPORTS) if a.report == "all" else a.report.split(",")
    unknown = [k for k in kinds if k not in REPORTS]
    if unknown:
        raise ProjectError(f"Unknown report: {', '.join(unknown)}. Choose from: {', '.join(REPORTS)}")
    report(a, kinds, a.format)


# Deliverables

def project_charter(a):
    report(a, ["charter"], a.format)


def project_plan(a):
    data = load(a.project)
    schedule_csv(a, data)
    report(a, ["pmp"], a.format, data)


def wbs(a):
    data = load(a.project)
    if a.outline:
        if leaves(data) and not a.replace:
            raise ProjectError("The project already has tasks. Add --replace to discard them.")
        if (data.get("baseline") or {}).get("approved_by"):
            raise ProjectError("An approved baseline exists. Raise a change request instead of replacing the WBS.")
        outline_into(data, a.outline)
        data["raci"], data["milestone_sequence"] = {}, []
        data.pop("baseline", None)
        schedule(data)
        save_project(a, data)
    report(a, [], "xlsx,csv", data)


def gantt_chart(a):
    show(*gantt(load(a.project), a.out))


def risk_register(a):
    data = load(a.project)
    if a.add:
        fields = dict(item.partition("=")[::2] for item in a.set)
        print("Added", authoring.add_record(data, a.add, fields, a.by))
        save_project(a, data)
    elif a.close:
        authoring.set_record_status(data, a.close, "Closed", a.by)
        save_project(a, data)
    else:
        rows = [dict(r, score=r["probability"] * r["impact"]
                     if number(r.get("probability")) and number(r.get("impact")) else None) for r in data["risks"]]
        rows.sort(key=lambda r: -(r["score"] or 0))
        for r in rows:
            print(f"{str(r.get('id')):10}{str(r['score'] or '-'):>4}  {str(r.get('status', 'Open')):10}"
                  f"{r.get('owner') or 'NO OWNER':12}{r.get('description')}")
        write_table(a, f"{data['project']['id']}_Risk_Register.csv", rows,
                    ["id", "description", "category", "probability", "impact", "score", "owner", "mitigation",
                     "contingency", "status"])


def budget_plan(a):
    data = load(a.project)
    months = optimize.monthly_budget(data)
    write_table(a, f"{data['project']['id']}_Budget_Plan.csv", months, ["month", "planned", "cumulative"])
    currency = data["project"].get("currency", "")
    for m in months:
        print(f"{m['month']}  {money(m['planned']):>14}  {money(m['cumulative']):>14} {currency}")
    contingency = (data.get("budget") or {}).get("contingency")
    print(f"Task budgets {money(months[-1]['cumulative'])}, contingency {money(contingency)} (held apart).")


def raci_matrix(a):
    data = load(a.project)
    drafted = authoring.draft_raci(data, a.overwrite)
    print(f"Drafted {len(drafted)} RACI row(s). Recommendation: confirm with the team.")
    for f in validate(data):
        if f["code"] == "raci":
            print("CHECK:", f["message"])
    people = sorted({p for row in data["raci"].values() for p in row})
    rows = [dict(data["raci"].get(t["id"], {}), task=t["id"], name=t.get("name")) for t in leaves(data)]
    write_table(a, f"{data['project']['id']}_RACI.csv", rows, ["task", "name", *people])
    if drafted and a.save:
        save_project(a, data)


def project_reports(a):
    data = load(a.project)
    report(a, AUDIENCES[a.audience], a.format, data)
    print("Created", dashboard([data], a.out))


# Industries

def industry(a):
    profile = profile_of(a.slug)
    lang = a.lang or "en"
    if a.action == "new":
        a.industry, a.list, a.csv, a.outline = a.slug, False, None, None
        project_planner(a)
    elif a.action == "types":
        for key, t in profile["types"].items():
            print(f"{key:30}{t['name'][lang]}")
    elif a.action == "kpi":
        industry_kpi(a, profile, lang)
    else:
        print(checklist(profile, lang))


def industry_kpi(a, profile, lang):
    """Compute KPIs; with --project, keep the figures in the project file so monitoring shows them."""
    rows = kpis(profile, a.set, lang)  # checks keys and numbers before anything is stored
    if a.project:
        data = load(a.project)
        if data["project"].get("industry", a.slug) != a.slug:
            raise ProjectError(f"This project belongs to {data['project']['industry']}, not {a.slug}.")
        day = a.date or data["project"].get("status_date")
        if a.set:
            if not a.save:
                raise ProjectError("--save FILE is required to keep the figures.")
            if not parse_date(day, "--date"):
                raise ProjectError("--date is required when the project has no status date.")
            for item in a.set:
                key, _, pair = item.partition("=")
                top, _, bottom = pair.partition("/")
                data.setdefault("kpi_log", []).append(
                    {"key": key, "numerator": finite(top), "denominator": finite(bottom), "date": day})
            data["project"]["industry"] = a.slug  # monitoring looks the formulas up by this
            save_project(a, data)
        rows = kpis(profile, latest_kpis(data, profile), lang)
    for r in rows:
        value = "not available" if r["value"] is None else f"{r['value']:,.2f} {r['unit']}"
        print(f"{r['key']:22}{value:>22}  {r['better']} is better  ({r['needs']})")


def next_step(a):
    data = load(a.project)
    print("\n".join(gates.lines(data)))
    if a.gate:
        failing = gates.blocked(gates.gates(data), a.gate)
        for item in failing:
            print("BLOCKED", item)
        return 1 if failing else 0


def parser():
    ap = argparse.ArgumentParser(prog="pm.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)

    def add(name, help_, project=True, out=True, fmt=None, change=False):
        p = sub.add_parser(name, help=help_, description=help_)
        p.set_defaults(fn=globals()[name.replace("-", "_")])
        if project:
            p.add_argument("project", help="project JSON file")
        if out:
            p.add_argument("--out", default="out", help="output folder (default: out)")
            p.add_argument("--lang", choices=["en", "id"], help="report language")
        if fmt:
            p.add_argument("--format", default=fmt, help=f"comma list of md,docx,pdf,xlsx,csv,json (default: {fmt})")
        if change:
            p.add_argument("--save", help="write the changed project to this file")
        return p

    def new_project_arguments(p):
        p.add_argument("--id")
        p.add_argument("--name")
        p.add_argument("--start", help="YYYY-MM-DD")
        p.add_argument("--save", help="new project file")

    p = add("project-initiation", "Readiness check and charter", fmt="md", change=True)
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE",
                   help="record a charter fact, for example sponsor=Name or objectives=Text; repeatable")
    p.add_argument("--by", help="who supplied the facts given with --set")

    p = add("project-planning", "Schedule, RACI draft and baseline", change=True)
    p.add_argument("--baseline-approved-by", help="set the baseline; name of the person who approved it")
    p.add_argument("--baseline-draft", action="store_true", help="set an unapproved draft baseline")
    p.add_argument("--change-request", help="approved change that allows re-baselining")

    p = add("project-execution", "Record actuals, one task or a CSV batch", out=False, change=True)
    p.add_argument("--csv", help="columns task,percent,date,actual_cost,by; blank percent rows are skipped")
    p.add_argument("--task")
    p.add_argument("--percent", type=finite)
    p.add_argument("--date", help="YYYY-MM-DD")
    p.add_argument("--actual-cost", type=finite)
    p.add_argument("--by")
    p.add_argument("--status-date", help="move project.status_date")

    p = add("project-monitoring", "Run the whole cycle for one or more projects", project=False, fmt="md")
    p.add_argument("project", nargs="+", help="project JSON file(s)")
    p.add_argument("--cadence", choices=list(automate.CADENCE), default="weekly")
    p.add_argument("--as-of", help="status date for this run: YYYY-MM-DD or 'today'")
    p.add_argument("--fail-on", choices=["never", "amber", "red"], default="never")

    p = add("project-control", "Log, decide or simulate a change", out=False, change=True)
    action = p.add_mutually_exclusive_group()
    action.add_argument("--new", metavar="DESCRIPTION")
    action.add_argument("--what-if", metavar="TASK:CALENDAR_DAYS")
    action.add_argument("--id", help="change request to move to --status")
    p.add_argument("--status")
    p.add_argument("--by")
    p.add_argument("--delay", action="append", default=[], metavar="TASK:WORKING_DAYS")
    p.add_argument("--cost", type=finite, default=0)
    p.add_argument("--justification")

    add("project-closure", "Closure readiness and lessons", fmt="md,docx")

    add("pmbok", "Coverage of the ten knowledge areas")
    p = add("prince2", "Stage status against time and cost tolerances")
    p.add_argument("--time-tolerance", type=int, default=5, help="working days of slip allowed per stage")
    p.add_argument("--cost-tolerance", type=finite, default=10.0, help="cost variance allowed per stage, percent")
    p = add("agile", "Velocity and burndown from a backlog", project=False, out=False)
    p.add_argument("project", nargs="?", help="project JSON with 'backlog' and 'sprints'")
    p.add_argument("--csv", help="columns id,points,sprint,status")
    p = add("scrum", "Fill the next sprint from an ordered backlog", project=False)
    p.add_argument("--csv", required=True, help="columns id,points,sprint,status in priority order")
    p.add_argument("--capacity", type=finite, help="story points; default is recent velocity")
    p = add("kanban", "Work in progress, cycle time and throughput", out=False)
    p.add_argument("--wip-limit", type=int, default=3, help="activities in progress allowed per owner")
    p = add("lean", "Flow efficiency and takt from a value stream", project=False, out=False)
    p.add_argument("--csv", required=True, help="columns step,process_time,wait_time")
    p.add_argument("--available", type=finite, help="available time per period, same unit")
    p.add_argument("--demand", type=finite, help="units wanted per period")
    p = add("six-sigma", "DPMO, sigma level and process capability", project=False, out=False)
    p.add_argument("--defects", type=finite)
    p.add_argument("--units", type=finite)
    p.add_argument("--opportunities", type=finite, help="defect opportunities per unit")
    p.add_argument("--csv", help="column value: one measurement per row")
    p.add_argument("--lsl", type=finite, help="lower specification limit")
    p.add_argument("--usl", type=finite, help="upper specification limit")
    add("waterfall", "Phase gates and work started too early", out=False)
    p = add("cpm", "Critical and near-critical activities", out=False)
    p.add_argument("--forecast", action="store_true", help="apply actuals as of status_date")
    p.add_argument("--near", type=int, default=3, help="float that counts as near critical")
    add("critical-chain", "Project buffer and buffer consumption")
    add("earned-value-management", "Earned value, indices and three forecasts", fmt="md")

    p = add("project-planner", "Create a project from an industry, CSV or outline", project=False, out=False)
    p.add_argument("--list", action="store_true", help="list industries")
    p.add_argument("--industry")
    p.add_argument("--type", help="project type within the industry")
    p.add_argument("--lang", choices=["en", "id"])
    source = p.add_mutually_exclusive_group()
    source.add_argument("--csv", help="task list in the templates/wbs-template.csv columns")
    source.add_argument("--outline", help="indented text outline")
    new_project_arguments(p)
    p = add("schedule-optimizer", "Ways to bring the finish date forward")
    p.add_argument("--target", help="YYYY-MM-DD; default is the project end date")
    p.add_argument("--max-cut", type=finite, default=0.25, help="largest share of an activity to cut or overlap")
    add("risk-analyzer", "Warnings, escalations and the risk report", fmt="md")
    add("budget-analyzer", "Cost by phase, overruns and contingency")
    p = add("resource-optimizer", "Load, overallocation and levelling suggestions", fmt="md", change=True)
    p.add_argument("--level", action="store_true", help="suggest delays within float")
    add("progress-analyzer", "Behind plan, blocked, slipping and starting soon")
    p = add("report-generator", "Any of the report types", fmt="md")
    p.add_argument("--report", default="weekly", help="comma list or 'all': " + ", ".join(REPORTS))

    add("project-charter", "Project charter", fmt="md,docx,pdf")
    add("project-plan", "Project management plan and schedule", fmt="md,docx")
    p = add("wbs", "Export the WBS, or build it from an outline", change=True)
    p.add_argument("--outline")
    p.add_argument("--replace", action="store_true", help="discard existing tasks")
    add("gantt-chart", "Gantt as CSV, HTML and Excel")
    p = add("risk-register", "List and export risks, or add and close records", change=True)
    action = p.add_mutually_exclusive_group()
    action.add_argument("--add", choices=list(authoring.REGISTERS))
    action.add_argument("--close", metavar="ID")
    p.add_argument("--set", action="append", default=[], metavar="FIELD=VALUE")
    p.add_argument("--by")
    add("budget-plan", "Monthly time-phased budget")
    p = add("raci-matrix", "Draft missing RACI rows and export the matrix", change=True)
    p.add_argument("--overwrite", action="store_true", help="redraft existing rows too")
    p = add("project-reports", "Report pack for an audience, with dashboard", fmt="md")
    p.add_argument("--audience", choices=list(AUDIENCES), default="management")

    p = sub.add_parser("next", help="Which stage the project is in and what to run next")
    p.set_defaults(fn=next_step)
    p.add_argument("project", help="project JSON file")
    p.add_argument("--gate", choices=["initiation", "planning", "execution", "closure"],
                   help="exit 1 unless every required check up to this gate passes")

    p = add("industry", "New project, types, KPIs or checklist for one industry", project=False, out=False)
    p.add_argument("slug", help="industry folder name")
    p.add_argument("action", choices=["new", "types", "kpi", "checklist"])
    p.add_argument("--type", help="project type; 'types' lists them")
    p.add_argument("--project", help="kpi: project file that keeps the figures")
    p.add_argument("--date", help="kpi: date of the figures, default the status date")
    p.add_argument("--set", action="append", default=[], metavar="KPI=NUMERATOR/DENOMINATOR")
    p.add_argument("--lang", choices=["en", "id"])
    new_project_arguments(p)
    return ap


COMMANDS = [c for c in next(a for a in parser()._actions if isinstance(a, argparse._SubParsersAction)).choices
            if c not in ("industry", "next")]


def main(argv=None):
    a = parser().parse_args(argv)
    return a.fn(a)


def run_skill(*prefix):
    """Entry point of the skill scripts: fixed leading arguments, then the user's."""
    run(lambda: main([*prefix, *sys.argv[1:]]))


if __name__ == "__main__":
    run(main)
