# Install in OpenAI Codex

Run the commands from the repository root. On Windows use `py` if `python` is not found.

```
python engine/automation-project-management/scripts/install.py --tool codex
```

Installs into `~/.agents/skills`, or `<project>/.agents/skills` with `--project PATH`.

Use the installer. This repository ships no Codex plugin manifest. The flat `skills/` folder holds the same skills if you prefer to copy them by hand.
