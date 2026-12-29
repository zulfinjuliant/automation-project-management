import subprocess
import sys

import pytest

import install


def test_all_tools_use_three_folders(tmp_path):
    found = install.targets(["all"], tmp_path)
    assert sorted(str(p.relative_to(tmp_path)).replace("\\", "/") for p in found) == [
        ".agents/skills", ".claude/skills", ".hermes/skills", ".qoder/skills"]
    assert sum(len(t) for t in found.values()) == 12


def test_install_refuses_to_overwrite_without_force(tmp_path):
    dest = tmp_path / "s" / install.NAME
    assert install.install(dest, dry_run=True).startswith("would") and not dest.exists()
    install.install(dest)
    assert (dest / "SKILL.md").exists() and (dest / "scripts" / "calculate_cpm.py").exists()
    with pytest.raises(ValueError, match="--force"):
        install.install(dest)
    assert install.install(dest, force=True).startswith("installed")


def test_force_never_deletes_foreign_folders(tmp_path):
    dest = tmp_path / install.NAME
    dest.mkdir()
    (dest / "keep.txt").write_text("mine")
    with pytest.raises(ValueError, match="remove it yourself"):
        install.install(dest, force=True)
    assert (dest / "keep.txt").read_text() == "mine"


def test_never_copies_into_itself():
    with pytest.raises(ValueError, match="inside"):
        install.install(install.SOURCE / "x" / install.NAME)


def test_installs_every_skill_or_none(tmp_path):
    foreign = tmp_path / "cpm"
    foreign.mkdir()
    (foreign / "SKILL.md").write_text("---\nname: cpm\n---\nmine\n", encoding="utf-8")
    with pytest.raises(ValueError, match="remove it yourself"):
        install.install_all(tmp_path, force=True)
    assert [p.name for p in tmp_path.iterdir()] == ["cpm"]
    (foreign / "SKILL.md").unlink()
    foreign.rmdir()
    assert len(install.install_all(tmp_path)) == 59
    assert (tmp_path / "cpm" / "scripts" / "cpm.py").exists()


def test_installed_side_by_side_skills_still_work(tmp_path):
    install.install_all(tmp_path)
    for script, args in (("mining/scripts/mining.py", ["checklist"]), ("cpm/scripts/cpm.py", ["--help"]),
                         ("project-planner/scripts/project_planner.py", ["--list"])):
        done = subprocess.run([sys.executable, str(tmp_path / script), *args], capture_output=True, text=True)
        assert done.returncode == 0 and done.stdout, done.stderr
    engine = tmp_path / install.NAME / "scripts" / "install.py"
    again = subprocess.run([sys.executable, str(engine), "--tool", "codex", "--project", str(tmp_path), "--dry-run"],
                           capture_output=True, text=True)
    assert again.stdout.count("would install") == 59, again.stderr
