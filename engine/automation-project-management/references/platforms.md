# Installing on agents

Each skill is a standard `SKILL.md` folder. There are 59: the engine `automation-project-management` and 58 skills from `core/`, `industries/`, `methodologies/`, `automation/` and `deliverables/`. They are installed side by side, because every skill uses the engine.

Run from the repository root or the unzipped plugin:

```
python engine/automation-project-management/scripts/install.py --tool TOOL
```

Add `--project PATH` to install for one project, `--dry-run` to preview, `--force` to update. Use `py` or `python3` where `python` is not available.

| Agent | TOOL | User folder | Project folder |
|---|---|---|---|
| Claude Code | claude-code | ~/.claude/skills | .claude/skills |
| Google Antigravity | antigravity | ~/.agents/skills | .agents/skills |
| OpenAI Codex | codex | ~/.agents/skills | .agents/skills |
| OpenCode | opencode | ~/.agents/skills | .agents/skills |
| GitHub Copilot | copilot | ~/.agents/skills | .agents/skills |
| Muse Code | muse | ~/.agents/skills | .agents/skills |
| Hermes Agent | hermes | ~/.hermes/skills | .hermes/skills, needs `hermes skills trust` |
| Cursor | cursor | ~/.agents/skills | .agents/skills |
| Grok Build | grok | ~/.agents/skills | .agents/skills |
| OpenClaw | openclaw | ~/.agents/skills | .agents/skills |
| Windsurf | windsurf | ~/.agents/skills | .agents/skills |
| Qoder | qoder | ~/.qoder/skills | .qoder/skills |

Claude in the web or desktop app: upload the plugin ZIP in Customize > Plugins.

`--tool all` writes four copies. Some agents read more than one of these folders and may list a skill twice, so install only for the agents you use.

Remove: delete `automation-project-management` and the other skill folders from the location above.

Upgrading from 2.x: delete `project-management-automation` and its command skill folders first. The names and layout changed.

The installer copies nothing into a folder where one of the 59 names already belongs to a skill that is not from this repository.

Scripts need Python 3.9 or later and permission to run commands. These tools change often; check their current documentation if a skill does not appear.
