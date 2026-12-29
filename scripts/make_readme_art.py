#!/usr/bin/env python3
"""Draw the README graphics in assets/readme/, each in a wide and a narrow layout.

Every number comes from the engine run on the construction demo; skills, folders and the version from the repository.
Needs: pip install fonttools brotli
"""
import argparse
import json
import sys
from collections import Counter
from datetime import date
from functools import lru_cache
from pathlib import Path

from readme_canvas import AMBER, BLUE, INK, PALE, SOFT, WHITE, Canvas

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "engine" / "automation-project-management"
VERSION = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
sys.path.insert(0, str(ENGINE / "scripts"))

from analyze_risks import CLOSED, analyze  # noqa: E402
from automate import actions as list_actions  # noqa: E402
from calculate_evm import planned_fraction  # noqa: E402
from generate_gantt import rows  # noqa: E402
from install import FOLDERS  # noqa: E402
from pm_common import Calendar, leaves, load  # noqa: E402

CATEGORIES = ("core", "methodologies", "industries", "automation", "deliverables")
AUTOMATIC = [("Validate", "Checks the project file"), ("Forecast", "Dates, cost and delay"),
             ("Compare", "Changes since last run"), ("Draft", "Actions for each owner"),
             ("Report", "Reports, Gantt, dashboard")]
DECISIONS = ["Approve a baseline", "Approve a change", "Send a message", "Close the project"]
AGENTS = [("Claude Code", "claude-code"), ("Google Antigravity", "antigravity"), ("OpenAI Codex", "codex"),
          ("OpenCode", "opencode"), ("Muse Code", "muse"), ("GitHub Copilot", "copilot"),
          ("Hermes Agent", "hermes")]


@lru_cache(maxsize=None)
def demo():
    """The construction demo and what the engine makes of it."""
    data = load(ENGINE / "templates" / "demo-project.json")
    a = analyze(data)
    project = data["project"]
    return {"data": data, "analysis": a, "tasks": {t["id"]: t for t in leaves(data)},
            "status": date.fromisoformat(project["status_date"]),
            "target": date.fromisoformat(project["end_date"]),
            "finish": date.fromisoformat(a["forecast"]["finish"])}


def short(day):
    day = date.fromisoformat(day) if isinstance(day, str) else day
    return f"{day.day} {day:%b}"


def heading(c, narrow, text, fill=INK):
    """Picture title. Returns the y below it."""
    size, margin = (48, 40) if narrow else (48, 64)
    lines = c.wrap(text, size, c.width - 2 * margin, 600)
    c.paragraph(margin, 78, lines, size, fill, 600, leading=1.15)
    return 78 + (len(lines) - 1) * size * 1.15


def footnote(c, narrow, fill=INK):
    d = demo()
    text = f"Included construction demo, simulated data. Status date {short(d['status'])} {d['status'].year}."
    size, margin = (26, 40) if narrow else (22, 64)
    lines = c.wrap(text, size, c.width - 2 * margin)
    c.paragraph(margin, c.height - 30 - (len(lines) - 1) * size * 1.3, lines, size, fill)


def phases():
    """Level 1 rows of the Gantt with budget-weighted progress."""
    data = demo()["data"]
    out = []
    for row in rows(data)[0]:
        if row["type"] == "summary" and row["level"] == 1:
            kids = [t for t in leaves(data) if t["id"].startswith(row["id"] + ".")]
            budget = sum(t.get("budget") or 0 for t in kids)
            done = sum((t.get("budget") or 0) * (t.get("progress") or 0) / 100 for t in kids)
            out.append((row["name"], date.fromisoformat(row["start"]), date.fromisoformat(row["finish"]),
                        done / budget if budget else 0))
    return out


def hero(narrow):
    d = demo()
    late = (d["finish"] - d["target"]).days
    assert late > 0, "the hero says the demo is late; reword it if the demo changes"
    title = "Automation project management"
    if narrow:
        c = Canvas(720, 1358, BLUE, title)
        margin, size, pitch, height = 40, 100, 100, 32
        for n, word in enumerate(("Automation", "project", "management")):
            c.text(margin, 128 + n * 102, word, size, WHITE, 600)
        c.text(margin, 402, "(for non-ICT)", 48, WHITE, 600)
        for n, part in enumerate(("One project file in. Forecasts,", "actions and reports out.")):
            c.text(margin, 474 + n * 44, part, 34, SOFT)
        c.text(margin, 570, f"Version {VERSION}", 30, WHITE, 600)
        top = 614
    else:
        c = Canvas(1280, 872, BLUE, title)
        margin, size, pitch, height = 64, 116, 48, 30
        c.text(margin, 152, "Automation", size, WHITE, 600)
        c.text(margin, 270, "project management", size, WHITE, 600)
        c.text(margin, 346, "(for non-ICT)", 56, WHITE, 600)
        c.text(margin, 412, "One project file in. Forecasts, actions and reports out.", 34, SOFT)
        c.text(c.width - margin, 412, f"Version {VERSION}", 28, WHITE, 600, "end")
        top = 480

    bars = phases()
    first = bars[0][1]
    days = (d["finish"] - first).days + 1
    span = c.width - 2 * margin - height

    def x(day):
        return margin + span * (day - first).days / days

    bottom = top + len(bars) * pitch
    status_x, target_x = x(d["status"]) + height, x(d["target"]) + height
    c.line(status_x, top - 14, status_x, bottom, AMBER, 4)
    c.line(target_x, top - 14, target_x, bottom, SOFT, 2, "6 6")

    for n, (name, start, end, done) in enumerate(bars):
        y = top + n * pitch + (34 if narrow else 0)
        left, width = x(start), max(x(end) + span / days - x(start) - 6, 8)
        c.bar(left, y, width, height, PALE)
        if done:
            c.bar(left, y, width * done, height, WHITE)
        if narrow:
            anchor = "end" if left + c.measure(name, 26) > c.width - margin else "start"
            c.text(left + width + height if anchor == "end" else left, y - 8, name, 26, WHITE, 400, anchor, BLUE)
        elif left + width + height + 14 + c.measure(name, 22) <= c.width - margin:
            c.text(left + width + height + 14, y + 18, name, 22, WHITE, halo=BLUE)
        else:
            c.text(left - 12, y + 18, name, 22, WHITE, 400, "end", BLUE)

    label = 24 if not narrow else 26
    c.text(status_x - 10, bottom + 30, f"Status {short(d['status'])}", label, WHITE, 600, "end")
    c.text(target_x - 10, bottom + 30, f"Target {short(d['target'])}", label, WHITE, 600, "end")
    note = [f"Included construction demo, simulated data. Forecast finish {short(d['finish'])}, {late} days late."]
    if narrow:
        note = ["Included construction demo, simulated data.", f"Forecast finish {short(d['finish'])}, {late} days late."]
    for n, part in enumerate(note):
        c.text(margin, c.height - 34 - (len(note) - 1 - n) * 36, part, 22 if not narrow else 28, SOFT)
    return c.svg()


def loop(narrow):
    title = "What one automation run does, and what waits for a named person"
    if narrow:
        c = Canvas(720, 1140, WHITE, title)
        c.text(40, 74, "What runs by itself", 48, INK, 600)
        for n, (step, detail) in enumerate(AUTOMATIC):
            y = 108 + n * 112
            c.bar(40, y, 544, 96, BLUE)
            c.text(150, y + 44, step, 38, WHITE, 600)
            c.text(150, y + 80, detail, 26, SOFT)
        c.text(40, 746, "What waits for you", 48, INK, 600)
        for n, decision in enumerate(DECISIONS):
            y = 780 + n * 86
            c.bar(40, y, 570, 70, AMBER)
            c.text(120, y + 47, decision, 34, INK, 600)
        return c.svg()
    c = Canvas(1280, 540, WHITE, title)
    c.text(64, 84, "What runs by itself", 48, INK, 600)
    for n, (step, detail) in enumerate(AUTOMATIC):
        left = 64 + n * 226
        c.bar(left, 118, 176, 72, BLUE)
        c.text(left + 124, 164, step, 30, WHITE, 600, "middle")
        c.text(left, 232, detail, 20, INK)
    c.line(64, 290, 1216, 290, INK, 2)
    c.text(64, 372, "What waits for you", 48, INK, 600)
    c.text(1216, 372, "Nothing is approved or sent automatically.", 24, INK, 400, "end")
    for n, decision in enumerate(DECISIONS):
        left = 64 + n * 286
        c.bar(left, 410, 222, 72, AMBER)
        c.text(left + 147, 454, decision, 22, INK, 600, "middle")
    return c.svg()


def install(narrow):
    title = "One skill set, seven agents"
    folders = {}
    for label, tool in AGENTS:
        folders.setdefault(FOLDERS[tool] + "/", []).append(label)
    if narrow:
        c = Canvas(720, 140 + sum(100 + len(v) * 50 for v in folders.values()), BLUE, title)
        y = heading(c, narrow, title, WHITE) + 40
        for folder, names in folders.items():
            c.bar(40, y, 400, 64, WHITE)
            c.text(90, y + 43, folder, 34, BLUE, 600)
            for n, name in enumerate(names):
                c.text(90, y + 112 + n * 50, name, 32, WHITE)
            y += 100 + len(names) * 50
        return c.svg()
    pitch, top = 56, 156
    c = Canvas(1280, top + pitch * len(AGENTS) + 40, BLUE, title)
    heading(c, narrow, title, WHITE)
    row = 0
    for folder, names in folders.items():
        middle = top + pitch * (row + (len(names) - 1) / 2)
        for n, name in enumerate(names):
            y = top + pitch * (row + n)
            c.text(340, y + 9, name, 28, WHITE, 400, "end")
            c.path([(366, y), (520, y), (640, middle), (760, middle)], PALE, 4)
        c.bar(760, middle - 25, 380, 50, WHITE)
        c.text(820, middle + 11, folder, 32, BLUE, 600)
        row += len(names)
    return c.svg()


def actions(narrow):
    d = demo()
    data, a = d["data"], d["analysis"]
    names = {r["id"]: r["name"] for r in data["resources"]}
    todo = list_actions(data, a, [])
    owners = Counter(x["owner"] for x in todo)
    ranked = sorted(owners, key=lambda o: (-owners[o], names.get(o, o)))
    title = f"{len(todo)} actions, {len(owners)} draft messages"
    pitch, top = (128, 170) if narrow else (58, 134)
    c = Canvas(720 if narrow else 1280, top + pitch * len(ranked) + 90, WHITE, title)
    heading(c, narrow, title)
    most = max(owners.values())
    for n, owner in enumerate(ranked):
        y = top + n * pitch
        kinds = Counter(x["kind"] for x in todo if x["owner"] == owner).most_common(2)
        summary = ", ".join(f"{kind} ({count})" for kind, count in kinds)
        label = names.get(owner, owner)
        if narrow:
            c.text(40, y + 24, label, 30, INK, 600)
            width = 560 * owners[owner] / most
            c.bar(40, y + 38, width, 30, BLUE)
            c.text(40 + width + 46, y + 63, str(owners[owner]), 30, INK, 600)
            c.text(40, y + 104, summary, 26, INK)
        else:
            c.text(360, y + 26, label, 26, INK, 600, "end")
            width = 260 * owners[owner] / most
            c.bar(384, y + 8, width, 24, BLUE)
            c.text(384 + width + 40, y + 29, str(owners[owner]), 26, INK, 600)
            c.text(740, y + 27, summary, 22, INK)
    footnote(c, narrow)
    return c.svg()


def behind(narrow):
    d = demo()
    cal = Calendar(d["data"])
    base = d["data"]["baseline"]["tasks"]
    late = []
    for w in d["analysis"]["warnings"]:
        if w["kind"] == "Task likely to be delayed":
            task, plan = d["tasks"][w["item"]], base[w["item"]]
            expected = planned_fraction(date.fromisoformat(plan["start"]), date.fromisoformat(plan["finish"]),
                                        d["status"], cal)
            late.append((task, round(100 * expected)))
    title = "Work that is 15 or more points behind plan"
    pitch, top = (176, 210) if narrow else (112, 172)
    c = Canvas(720 if narrow else 1280, top + pitch * len(late) + 70, WHITE, title)
    heading(c, narrow, title)
    left, full = (40, 600) if narrow else (560, 610)
    key_y = top - 34
    c.bar(left, key_y - 16, 30, 16, PALE)
    c.text(left + 58, key_y, "Planned by now", 24 if not narrow else 28, INK)
    c.bar(left + 300, key_y - 16, 30, 16, BLUE)
    c.text(left + 358, key_y, "Done", 24 if not narrow else 28, INK)
    for n, (task, expected) in enumerate(late):
        y = top + n * pitch
        blocked = task.get("status") == "Blocked"
        done = task.get("progress") or 0
        if narrow:
            lines = c.wrap(task["name"], 28, 640, 600)
            c.paragraph(40, y + 24, lines, 28, INK, 600, leading=1.2)
            bar_y = y + 36 + (len(lines) - 1) * 34
        else:
            lines = c.wrap(task["name"], 26, 440, 600)
            c.paragraph(64, y + 22, lines, 26, INK, 600, leading=1.2)
            bar_y = y + 4
        c.bar(left, bar_y, full * expected / 100, 22, PALE)
        c.bar(left, bar_y + 28, full * done / 100, 22, BLUE)
        note_size = 28 if narrow else 22
        note, note_y = f"{done}% done, {expected}% planned", bar_y + (82 if narrow else 76)
        c.text(left, note_y, note, note_size, INK)
        if blocked:
            x = left + c.measure(note, note_size) + 20
            c.bar(x, note_y - note_size, 116, note_size + 8, AMBER)
            c.text(x + 58 + note_size / 2, note_y, "Blocked", note_size, INK, 600, "middle")
    footnote(c, narrow)
    return c.svg()


def critical_levels():
    """Critical activities grouped by how many critical activities lie ahead of them, with their links."""
    d = demo()
    plan = d["analysis"]["forecast"]
    critical = set(plan["critical_path"])

    def before(task_id):
        """Critical activities directly ahead of this one, looking through milestones."""
        found = []
        for link in d["tasks"][task_id].get("predecessors", []):
            p = link["id"]
            if p in critical:
                for q in (before(p) if d["tasks"][p].get("type") == "milestone" else [p]):
                    if q not in found:
                        found.append(q)
        return found

    work = sorted((i for i in critical if d["tasks"][i].get("type") != "milestone"),
                  key=lambda i: (plan["tasks"][i]["start"], i))
    links, depth, reach = {}, {}, {}
    for i in work:
        direct = before(i)
        # a link already implied by another one would draw a line across the stations between them
        links[i] = [p for p in direct if not any(p in reach[q] for q in direct)]
        reach[i] = set(direct).union(*(reach[p] for p in direct))
        depth[i] = 1 + max((depth[p] for p in links[i]), default=-1)
    levels = [[i for i in work if depth[i] == n] for n in range(max(depth.values()) + 1)]
    # shortcut: room for two stations side by side; redraw the layout if the demo runs three in parallel
    assert max(map(len, levels)) <= 2
    return levels, links


def station(c, x, y, task_id, lines, size, anchor="middle", above=False):
    """A stop on the critical line with its name and forecast finish."""
    d = demo()
    blocked = d["tasks"][task_id].get("status") == "Blocked"
    c.circle(x, y, 13, AMBER if blocked else BLUE, AMBER if blocked else WHITE, 6)
    finish = short(d["analysis"]["forecast"]["tasks"][task_id]["finish"])
    text = [*lines, f"Blocked, {finish}" if blocked else finish]
    leading = size * 1.2
    if anchor == "start":
        tx, ty = x + 34, y + size * 0.35
    else:
        tx, ty = x, y - 30 - (len(text) - 1) * leading if above else y + 44
    for n, line in enumerate(text):
        last = n == len(text) - 1
        c.text(tx, ty + n * leading, line, size, SOFT if last else WHITE, 600 if last else 400, anchor)


def critical(narrow):
    d = demo()
    levels, links = critical_levels()
    title = "The work that sets the finish date"
    name = lambda i: d["tasks"][i]["name"]
    at = {}
    if narrow:
        pitch, top = 160, 190
        for n, level in enumerate(levels):
            for k, i in enumerate(level):
                at[i] = (60 + k * 340, top + n * pitch)
        c = Canvas(720, top + len(levels) * pitch + 60, BLUE, title)
        heading(c, narrow, title, WHITE)
        for i, (x, y) in at.items():
            for p in links[i]:
                px, py = at[p]
                c.path([(px, py), (px, y - 60), (x, y - 40), (x, y)], WHITE)
        for i, (x, y) in at.items():
            c_width = 250 if len(levels[[i in l for l in levels].index(True)]) > 1 else 580
            station(c, x, y, i, c.wrap(name(i), 26, c_width), 26, "start")
        footnote(c, narrow, SOFT)
        return c.svg()
    c = Canvas(1280, 640, BLUE, title)
    heading(c, narrow, title, WHITE)
    column, middle = 1152 / len(levels), 350
    above = set()
    for n, level in enumerate(levels):
        for k, i in enumerate(level):
            at[i] = (64 + column * (n + 0.5), middle if len(level) == 1 else 250 + k * 200)
            if len(level) > 1 and k == 0 or len(level) == 1 and n % 2 == 0:
                above.add(i)
    for i, (x, y) in at.items():
        for p in links[i]:
            px, py = at[p]
            turn = column / 3
            c.path([(px, py), (px + turn, py), (x - turn, y), (x, y)], WHITE)
    for i, (x, y) in at.items():
        station(c, x, y, i, c.wrap(name(i), 22, column - 14), 22, above=i in above)
    footnote(c, narrow, SOFT)
    return c.svg()


def money(narrow):
    d = demo()
    p = d["analysis"]["performance"]
    title = f"Schedule and cost on {short(d['status'])}"
    values = [("Planned by now", p["PV"]), ("Earned by now", p["EV"]), ("Spent by now", p["AC"]),
              ("Approved budget", p["BAC"]), ("Forecast at completion", p["EAC"])]
    over = p["EAC"] - p["BAC"]
    assert over > 0, "the picture says the demo is over budget; reword it if the demo changes"
    facts = [f"Schedule index {p['SPI']:.2f}: ${p['SPI']:.2f} of work done for each $1 planned.",
             f"Cost index {p['CPI']:.2f}: ${p['CPI']:.2f} of work done for each $1 spent."]
    pitch, top = (112, 150) if narrow else (62, 138)
    c = Canvas(720 if narrow else 1280, top + pitch * 5 + 40 + (320 if narrow else 220), WHITE, title)
    heading(c, narrow, title)
    left, full = (40, 500) if narrow else (400, 660)
    scale = full / max(v for _, v in values)
    for n, (label, value) in enumerate(values):
        y = top + n * pitch + (40 if n > 2 else 0)
        money_text = f"${value / 1e6:.2f}M"
        if narrow:
            c.text(40, y + 26, label, 30, INK)
            bar_y, height = y + 40, 34
        else:
            c.text(372, y + 25, label, 26, INK, 400, "end")
            bar_y, height = y + 4, 28
        c.bar(left, bar_y, value * scale, height, BLUE if n != 0 else PALE)
        if n == 4:
            c.bar(left + p["BAC"] * scale, bar_y, over * scale, height, AMBER)
        c.text(left + value * scale + height + 12, bar_y + height - 5, money_text, 30 if narrow else 26, INK, 600)
    y = top + pitch * 5 + 40
    facts.insert(0, f"Forecast is ${over / 1000:.0f}k over budget (amber).")
    size = 28 if narrow else 24
    for fact in facts:
        lines = c.wrap(fact, size, c.width - 128 if not narrow else 640)
        c.paragraph(40 if narrow else 64, y + size, lines, size, INK)
        y += len(lines) * size * 1.3 + 8
    footnote(c, narrow)
    return c.svg()


def risks(narrow):
    d = demo()
    register = d["analysis"]["register"]
    config = d["data"]["project"]["risk_config"]
    scale, high, severe = config["scale"], config["high"], config["critical"]
    ranked = [r for r in register["risks"] if r.get("status") not in CLOSED]
    title = f"{len(ranked)} open risks by probability and impact"
    size = 28 if narrow else 24
    cell = 116 if narrow else 84
    grid_x, grid_y = (96, 200) if narrow else (104, 176)
    grid_end = grid_y + cell * scale
    probe = Canvas(1, 1, WHITE, "")
    entries = [probe.wrap(r["description"], size, 520 if narrow else 540) for r in ranked]
    list_height = sum(len(e) * size * 1.3 + 14 for e in entries)
    height = grid_end + 130 + list_height + 190 if narrow else max(grid_end + 230, grid_y + list_height + 80)
    c = Canvas(720 if narrow else 1280, int(height), WHITE, title)
    heading(c, narrow, title)
    c.text(grid_x, grid_y - 18, "Probability", size, INK, 600)
    for probability in range(1, scale + 1):
        y = grid_y + (scale - probability) * cell
        c.text(grid_x - 22, y + cell / 2 + 9, str(probability), size, INK, 400, "end")
        for impact in range(1, scale + 1):
            x = grid_x + (impact - 1) * cell
            score = probability * impact
            fill = BLUE if score >= severe else PALE if score >= high else SOFT
            c.rect(x + 2, y + 2, cell - 4, cell - 4, fill)
            numbers = [str(n + 1) for n, r in enumerate(ranked)
                       if r["probability"] == probability and r["impact"] == impact]
            if numbers:
                c.text(x + cell / 2, y + cell / 2 + 10, ", ".join(numbers), 30, WHITE if fill == BLUE else INK,
                       600, "middle")
    for impact in range(1, scale + 1):
        c.text(grid_x + (impact - 0.5) * cell, grid_end + 32, str(impact), size, INK, 400, "middle")
    c.text(grid_x + scale * cell, grid_end + 68, "Impact", size, INK, 600, "end")

    x, y = (40, grid_end + 130) if narrow else (640, grid_y + 4)
    c.text(c.width - (40 if narrow else 64), y - 14, "Score", size, INK, 600, "end")
    for n, (risk, lines) in enumerate(zip(ranked, entries)):
        c.text(x + 36, y + size * 0.8, str(n + 1), size, INK, 600, "end")
        c.paragraph(x + 56, y + size * 0.8, lines, size, INK)
        c.text(c.width - (40 if narrow else 64), y + size * 0.8, str(risk["score"]), size, INK, 600, "end")
        y += len(lines) * size * 1.3 + 14
    key = f"Score is probability times impact. Dark: {severe} or more. Middle: {high} to {severe - 1}."
    key_lines = c.wrap(key, size - 2, 640 if narrow else 520)
    key_y = grid_end + 130 + list_height + 30 if narrow else grid_end + 124
    c.paragraph(40 if narrow else 64, key_y, key_lines, size - 2, INK)
    footnote(c, narrow)
    return c.svg()


def resources(narrow):
    d = demo()
    teams = d["analysis"]["resources"]
    title = "Team load against capacity"
    peak = {t["name"]: 100 * t["peak_pct"] / t["capacity_pct"] for t in teams if t["peak_pct"]}
    teams = sorted(teams, key=lambda t: (-peak.get(t["name"], 0), -t["average_utilization_pct"]))
    size = 28 if narrow else 24
    pitch, top = (92, 220) if narrow else (52, 172)
    c = Canvas(720 if narrow else 1280, top + pitch * len(teams) + (190 if narrow else 130), WHITE, title)
    heading(c, narrow, title)
    left, full = (40, 560) if narrow else (340, 660)
    scale = full / max(100, *peak.values())
    line_x = left + 100 * scale
    c.line(line_x, top - 14, line_x, top + pitch * len(teams), INK, 3)
    c.text(line_x, top - 26, "Capacity", size, INK, 600, "middle")
    for n, team in enumerate(teams):
        y = top + n * pitch
        average = team["average_utilization_pct"]
        if narrow:
            c.text(40, y + 28, team["name"], size, INK)
            bar_y = y + 40
        else:
            c.text(316, y + 26, team["name"], size, INK, 400, "end")
            bar_y = y + 8
        c.bar(left, bar_y, average * scale, 22, BLUE)
        high = peak.get(team["name"])
        value = f"{average:.0f}%"
        c.text(left + average * scale + 34, bar_y + 20, value, size, INK, 600)
        if high:
            end = left + high * scale
            start = left + average * scale + 34 + c.measure(value, size, 600) + 12
            c.line(start, bar_y + 11, end, bar_y + 11, AMBER, 6)
            c.bar(end - 8, bar_y, 8, 22, AMBER)
            label = f"peak {high:.0f}%"
            if narrow:
                c.text(end + 22, y + 28, label, size, INK, 600, "end", WHITE)
            else:
                c.text(end + 30, bar_y + 20, label, size, INK, 600)
    y = top + pitch * len(teams) + 44
    note = c.wrap("Bars show average load. Amber shows the highest load of an overallocated team.", size - 2,
                  640 if narrow else 1150)
    c.paragraph(40 if narrow else 64, y, note, size - 2, INK)
    footnote(c, narrow)
    return c.svg()


def taxonomy():
    """Skill folders by category, as they are in the repository."""
    return {c: sorted(p.name for p in (ROOT / c).iterdir() if p.is_dir()) for c in CATEGORIES}


def skills(narrow):
    groups = taxonomy()
    count = sum(map(len, groups.values()))
    title = f"{count} skills, one engine"
    if narrow:
        height = 130 + sum(120 + ((len(v) + 1) // 2) * 42 for v in groups.values())
        c = Canvas(720, height, WHITE, title)
        c.text(40, 70, title, 48, INK, 600)
        y = 108
        for group, names in groups.items():
            c.bar(40, y, 420, 56, BLUE)
            c.text(84, y + 39, f"{group} ({len(names)})", 32, WHITE, 600)
            y += 98
            for n, name in enumerate(names):
                c.text(40 + (n % 2) * 340, y + (n // 2) * 42, name, 26, INK)
            y += ((len(names) + 1) // 2) * 42 + 22
        return c.svg()
    half = (len(groups["industries"]) + 1) // 2
    # industries is twice the size of any other group, so it takes two columns
    columns = [(64, [("core", groups["core"]), ("automation", groups["automation"])]),
               (282, [("methodologies", groups["methodologies"])]),
               (530, [("industries", groups["industries"][:half])]),
               (780, [("", groups["industries"][half:])]),
               (1048, [("deliverables", groups["deliverables"])])]
    tallest = max(sum(80 + len(names) * 34 for _, names in blocks) for _, blocks in columns)
    c = Canvas(1280, 122 + tallest + 40, WHITE, title)
    c.text(64, 84, title, 48, INK, 600)
    for left, blocks in columns:
        y = 122
        for group, names in blocks:
            if group:
                label = f"{group} ({len(groups[group])})"
                c.bar(left, y, 414 if group == "industries" else c.measure(label, 20, 600) + 24, 46, BLUE)
                c.text(left + 34, y + 31, label, 20, WHITE, 600)
            y += 84
            for name in names:
                c.text(left, y, name, 19, INK)
                y += 34
            y -= 4
    return c.svg()


PICTURES = {f.__name__: f for f in (hero, loop, install, actions, behind, critical, money, risks, resources, skills)}


def build(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for name, draw in PICTURES.items():
        for narrow in (False, True):
            path = out / f"{name}{'-narrow' if narrow else ''}.svg"
            path.write_bytes(draw(narrow).encode("utf-8"))
            made.append(path)
    return made


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(ROOT / "assets" / "readme"))
    for made_file in build(ap.parse_args().out):
        print("Created", made_file)
