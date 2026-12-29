# Install in Hermes Agent

Run the commands from the repository root. On Windows use `py` if `python` is not found.

```
python engine/automation-project-management/scripts/install.py --tool hermes
```

Installs into `~/.hermes/skills`. With `--project PATH` the skills go to `<project>/.hermes/skills`, and Hermes loads them only after `hermes skills trust`.
