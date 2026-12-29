# Contributing

1. Fork, branch, and keep one change per pull request.
2. Follow `AGENTS.md`.
3. Add or update a test in `tests/` for any change in behaviour.
4. Run the checks:

```
python scripts/test_repo.py
python -m pytest -q tests
```

Never commit real project files. They often hold names, costs and contract details.

To release, set the same version in `package.json` and every `plugin.json`. `scripts/test_repo.py` fails when they differ.
