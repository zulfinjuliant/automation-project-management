"""Shared loading, calendar and output helpers. Standard library only."""
import copy
import csv
import hashlib
import json
import math
import os
import re
import sys
from datetime import date, timedelta


class ProjectError(Exception):
    """Input is missing or invalid. The message is meant for the user."""


def check_id(project):
    """Output files are named after the project id."""
    pid = str(project.get("id") or "")
    if any(c in pid for c in '/\\:*?"<>|') or pid.startswith("."):
        raise ProjectError(f"project.id {pid!r} cannot be used in a file name.")


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise ProjectError(f"File not found: {path}")
    except json.JSONDecodeError as e:
        raise ProjectError(f"{path} is not valid JSON: line {e.lineno}, {e.msg}")
    except UnicodeDecodeError:
        raise  # run() explains this one
    except (ValueError, RecursionError) as e:  # a number or a nesting Python will not read
        raise ProjectError(f"{path} cannot be read: {e}")
    if not isinstance(data, dict) or not isinstance(data.get("project"), dict):
        raise ProjectError("Project file needs a top-level 'project' object. See references/data-model.md.")
    check_id(data["project"])
    for key in ("tasks", "resources", "risks", "assumptions", "issues", "dependencies", "change_requests",
                "facts", "vendors", "quality_checks", "audit_events"):
        if not isinstance(data.setdefault(key, []), list) or any(not isinstance(x, dict) for x in data[key]):
            raise ProjectError(f"'{key}' must be a list of objects.")
    from shape import check  # shape imports this module
    check(data)
    return data


def save(path, data):
    if isinstance(data.get("project"), dict) and isinstance(data.get("tasks"), list):
        from shape import check
        try:
            check(copy.deepcopy(data))  # never write a file that load() would refuse
        except ProjectError as e:
            raise ProjectError(f"{path} not written: {e}")
    try:
        body = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False)
        body.encode("utf-8")
    except ValueError as e:  # NaN, Infinity or a broken character
        raise ProjectError(f"{path} not written: {e}")
    path = os.path.realpath(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # written beside the target and swapped in, so a full disk or a kill cannot truncate the project
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        f.write(body)
    os.replace(path + ".tmp", path)


def parse_date(value, field="date"):
    if not value:
        return None
    try:
        parsed = date.fromisoformat(value)
        # dates are compared as text elsewhere, so the other ISO spellings Python 3.11 accepts are refused
        # calendar arithmetic overflows near the year 9999
        if parsed.isoformat() == value and 1900 <= parsed.year <= 9000:
            return parsed
    except (ValueError, TypeError):
        pass
    raise ProjectError(f"{field}: '{value}' is not a YYYY-MM-DD date from 1900 to 9000.")


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def finite(text):
    "float() for values a person types: nan and inf are not figures."
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(text)
    return value


def leaves(data):
    """Schedulable records: tasks and milestones, not summary rows."""
    return [t for t in data["tasks"] if t.get("type", "task") != "summary"]


class Calendar:
    def __init__(self, data):
        cal = data.get("calendar") or {}
        days = cal.get("working_days")
        if not days or any(d not in range(7) for d in days):
            raise ProjectError("calendar.working_days is required (0=Monday ... 6=Sunday).")
        self.days = set(days)
        self.holidays = {parse_date(h, "holiday") for h in cal.get("holidays", [])}
        self.start = parse_date(data["project"].get("start_date"), "project.start_date")
        if not self.start:
            raise ProjectError("project.start_date is missing. A schedule cannot be dated without it.")
        self._dates = []
        self._next = self.start

    def is_working(self, d):
        return d.weekday() in self.days and d not in self.holidays

    def date(self, index):
        """Date of the index-th working day (0 = first working day on or after start)."""
        while len(self._dates) <= index:
            if self.is_working(self._next):
                self._dates.append(self._next)
            self._next += timedelta(1)
            if (self._next - self.start).days > 36500:
                raise ProjectError("Schedule runs past 100 years. Check durations and holidays.")
        return self._dates[index]

    def index(self, d):
        """Number of working days before d (so a working day d has date(index(d)) == d)."""
        n = 0
        while self.date(n) < d:
            n += 1
        return n

    def elapsed(self, d):
        """Working days from project start up to and including d (0 when d is before the start)."""
        return self.index(d) + (1 if d >= self.start and self.is_working(d) else 0)


def baseline_digest(baseline):
    body = json.dumps(baseline.get("tasks", {}), sort_keys=True)
    return hashlib.sha256(body.encode()).hexdigest()[:16]


def safe_cell(value):
    """Stop text from uploaded documents being executed as a spreadsheet formula."""
    if isinstance(value, str):
        value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", value)  # Excel rejects these
    if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@"):
        return "'" + value
    return value


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writerow({k: safe_cell(k) for k in fields})
        for r in rows:
            w.writerow({k: safe_cell(flat(r.get(k))) for k in fields})


def flat(v):
    if v is None:
        return ""
    if isinstance(v, list):
        return "; ".join(str(flat(x)) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False)
    return v


def run(main):
    """Turn expected errors into a clear message and exit code 2."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")  # a legacy console must not stop a command
    try:
        sys.exit(main() or 0)
    except ProjectError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(2)
    except UnicodeDecodeError as e:
        print(f"ERROR: a file is not UTF-8 text. Save it as UTF-8 and run again. ({e.reason})", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(2)
    except csv.Error as e:
        print(f"ERROR: a CSV file cannot be read: {e}", file=sys.stderr)
        sys.exit(2)
    except OverflowError as e:
        print(f"ERROR: a number or date is too large to calculate with: {e}", file=sys.stderr)
        sys.exit(2)
