# Install in Google Antigravity

Run the commands from the repository root. On Windows use `py` if `python` is not found.

## As a plugin

```
agy plugin install https://github.com/<owner>/<repo>
agy plugin install /path/to/repo
```

## As skill folders

```
python engine/automation-project-management/scripts/install.py --tool antigravity
```

Installs into `~/.agents/skills`, or `<project>/.agents/skills` with `--project PATH`.
