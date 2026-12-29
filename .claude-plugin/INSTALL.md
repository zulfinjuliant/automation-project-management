# Install in Claude Code

Run the commands from the repository root. On Windows use `py` if `python` is not found.

## As a plugin

```
claude plugin marketplace add <owner>/<repo>
claude plugin install automation-project-management@pm-automation
```

A local checkout works too: `claude plugin marketplace add /path/to/repo`.

## As skill folders

```
python engine/automation-project-management/scripts/install.py --tool claude-code
```

Installs into `~/.claude/skills`. Add `--project PATH` for one project.

In the Claude app, build the ZIP with `python scripts/build.py` and upload `dist/automation-project-management-plugin.zip` under Customize > Plugins.
