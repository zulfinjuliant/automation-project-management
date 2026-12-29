# Install in GitHub Copilot

Run the commands from the repository root. On Windows use `py` if `python` is not found.

## As a plugin (Copilot CLI)

```
copilot plugin marketplace add <owner>/<repo>
copilot plugin install automation-project-management@pm-automation
```

A local checkout works too: `copilot plugin marketplace add /path/to/repo`. Installing a repository or folder directly is deprecated in Copilot CLI.

## As skill folders

```
python engine/automation-project-management/scripts/install.py --tool copilot
```

Installs into `~/.agents/skills`. For agent mode or the cloud agent on one repository, add `--project PATH` and commit `.agents/skills/`.
