# Agent instructions

For planning, tracking or automating a project, use the `automation-project-management` skill in `engine/`, or the narrower skill in `core/`, `industries/`, `methodologies/`, `automation/` or `deliverables/`.

`skills/` holds a generated copy of every skill. Do not edit it: change the category folders, then run `python scripts/sync_skills.py`.

When you change this repository:

1. Keep the logic in `engine/automation-project-management/scripts/`. Every other skill script only calls `pm.py`.
2. A new command needs a `pm.py` subcommand, a skill folder with `SKILL.md` and `scripts/`, and a row in `README.md`. A new industry needs a folder in `industries/` with `profile.json`, `types.json`, `SKILL.md` and `scripts/`.
3. A skill description says what it does and the words people use to ask for it, English and Indonesian. Add a prompt to `tests/triggers.json` and run `python scripts/eval_triggers.py`.
4. Use the standard library. `openpyxl`, `python-docx` and `reportlab` stay optional.
5. Run `python scripts/test_repo.py` and `python -m pytest -q tests` before you report the change as done.
6. Never add code that approves, sends or publishes without a named person.
7. IT, ICT, telecom and NOC projects are out of scope.
