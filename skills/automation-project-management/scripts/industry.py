"""Industry profiles. Each industry skill keeps its own profile.json; the engine only reads them."""
import json
from pathlib import Path

from pm_common import ProjectError, finite

SKILL = Path(__file__).resolve().parent.parent


def load_profiles():
    """Profiles beside this skill (installed) or under industries/ (repository), by folder name."""
    home = SKILL.parent
    files = sorted(home.glob("*/profile.json")) or sorted(home.parent.glob("industries/*/profile.json"))
    profiles = {}
    for path in files:
        try:
            profile = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue  # beside an installed skill this can be somebody else's file
        if isinstance(profile, dict) and {"phases", "roles", "kpis"} <= set(profile):
            extra = path.parent / "types.json"
            try:
                profile["types"] = json.loads(extra.read_text(encoding="utf-8")) if extra.is_file() else {}
            except (OSError, ValueError) as e:
                raise ProjectError(f"{extra}: {e}")
            profiles[path.parent.name] = profile
    return profiles


def profile_of(slug):
    profiles = load_profiles()
    if slug not in profiles:
        raise ProjectError(f"Unknown or not installed industry '{slug}'. Available: {', '.join(profiles) or 'none'}")
    return profiles[slug]


def kpis(profile, given, lang="en"):
    """given: ['key=numerator/denominator', ...]. A KPI without numbers stays 'not available'."""
    values = {}
    known = [k["key"] for k in profile["kpis"]]
    for item in given:
        key, _, pair = item.partition("=")
        top, _, bottom = pair.partition("/")
        if key not in known:
            raise ProjectError(f"Unknown KPI '{key}'. Choose from: {', '.join(known)}")
        try:
            values[key] = (finite(top), finite(bottom))
        except ValueError:
            raise ProjectError(f"--set needs KEY=NUMERATOR/DENOMINATOR, got '{item}'.")
    rows = []
    for k in profile["kpis"]:
        top, bottom = values.get(k["key"], (None, None))
        value = None if not bottom else top * k["factor"] / bottom
        rows.append({"key": k["key"], "name": k[lang], "value": value, "unit": k["unit"], "better": k["better"],
                     "needs": f"{k['numerator']} / {k['denominator']}"})
    return rows


def latest_kpis(data, profile):
    """The newest recorded figures per KPI, as 'key=numerator/denominator' strings."""
    known = {k["key"] for k in profile["kpis"]}
    newest = {e["key"]: e for e in sorted(data.get("kpi_log", []), key=lambda e: e.get("date") or "")
              if e.get("key") in known and "numerator" in e and "denominator" in e}
    return [f"{k}={e['numerator']}/{e['denominator']}" for k, e in newest.items()]


def checklist(profile, lang="en"):
    lines = [f"# {profile['name'][lang]}: {'daftar periksa' if lang == 'id' else 'checklist'}", ""]
    for title, items in (("Risiko untuk dinilai" if lang == "id" else "Risks to assess", profile["risks"]),
                         ("Pemeriksaan mutu" if lang == "id" else "Quality checks", profile["checks"])):
        lines += [f"## {title}", ""] + [f"- [ ] {item[lang]}" for item in items] + [""]
    title = "Aturan yang perlu dikonfirmasi" if lang == "id" else "Rules to confirm with a qualified person"
    lines += [f"## {title}", ""] + [f"- [ ] {item}" for item in profile["standards"]]
    return "\n".join(lines) + "\n"
