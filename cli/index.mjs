#!/usr/bin/env node
// Runs the Python installer, so `npx` users get the same checks as everyone else.
import { spawnSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const installer = join(root, "engine", "automation-project-management", "scripts", "install.py");
const args = process.argv.slice(2);

for (const python of ["python3", "python", "py"]) {
  // The Windows Store alias exists on PATH but cannot run, so probe the version first.
  if (spawnSync(python, ["--version"]).status !== 0) continue;
  const run = spawnSync(python, [installer, ...(args.length ? args : ["--help"])], { stdio: "inherit" });
  process.exit(run.status ?? 1);
}
console.error("Python 3.9 or later is required and was not found.");
process.exit(1);
