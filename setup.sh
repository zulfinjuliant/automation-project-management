#!/usr/bin/env bash
# Install the skills into this repository's own agent folders, for contributors.
# Pass --force to refresh an earlier copy. Folders that are not ours are never replaced.
set -euo pipefail
cd "$(dirname "$0")"
for python in python3 python py; do
  if "$python" --version >/dev/null 2>&1; then
    exec "$python" engine/automation-project-management/scripts/install.py --tool all --project . "$@"
  fi
done
echo "Python 3.9 or later is required." >&2
exit 1
