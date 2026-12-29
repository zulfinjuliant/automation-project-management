#!/usr/bin/env python3
"""Check that each prompt in tests/triggers.json ranks its own skill near the top.

This is a word-overlap proxy, not a model run: it catches descriptions that lack the words people use
and descriptions that are too alike, nothing more.
"""
import json
import math
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GROUPS = ("engine", "core", "industries", "methodologies", "automation", "deliverables")
STOP = set("a an and any are as at be by can do does for from has have how i if in is it its me my of on or our "
           "should so that the this to up us use we what when which who with yang dan di ke dari untuk ini itu "
           "apa saja saya kita agar atau pada dalam".split())


def words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in found if w not in STOP}


def descriptions():
    out = {}
    for group in GROUPS:
        for path in sorted((REPO / group).glob("*/SKILL.md")):
            text = path.read_text(encoding="utf-8")
            value = re.search(r"^description: (.+)$", text, re.M).group(1).strip()
            out[path.parent.name] = json.loads(value) if value.startswith('"') else value  # YAML allows both
    return out


def rank(prompt, skills):
    """Skill names, best match first; rare words weigh more than common ones."""
    bags = {name: words(f"{name} {text}") for name, text in skills.items()}
    weight = {w: math.log(len(bags) / sum(w in bag for bag in bags.values()))
              for w in words(prompt) if any(w in bag for bag in bags.values())}
    return sorted(bags, key=lambda n: (-sum(v for w, v in weight.items() if w in bags[n]), n))


def evaluate(cases, skills, top=3):
    misses = []
    for case in cases:
        order = rank(case["prompt"], skills)
        if case["skill"] not in order[:top]:
            misses.append((case["skill"], case["prompt"], order[:top]))
    first = sum(rank(c["prompt"], skills)[0] == c["skill"] for c in cases)
    return first, misses


def main():
    cases = json.loads((REPO / "tests" / "triggers.json").read_text(encoding="utf-8"))
    skills = descriptions()
    first, misses = evaluate(cases, skills)
    for skill, prompt, got in misses:
        print(f"MISS {skill}: {prompt!r} ranked {', '.join(got)}")
    print(f"{len(cases)} prompts, {len(skills)} skills: first place {first}, top three {len(cases) - len(misses)}")
    return 1 if misses else 0


if __name__ == "__main__":
    sys.exit(main())
