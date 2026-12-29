import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import sync_skills
from conftest import REPO

ROOT = Path(REPO)
SKILLS = ROOT / "skills"


def test_skills_folder_holds_every_skill_and_is_current():
    assert sync_skills.differences() == [], "run: python scripts/sync_skills.py"
    folders = [p for p in SKILLS.iterdir() if p.is_dir()]
    assert len(folders) == 59
    assert all((p / "SKILL.md").is_file() and list((p / "scripts").glob("*.py")) for p in folders)


def test_skills_folder_works_without_the_rest_of_the_repository(tmp_path):
    shutil.copytree(SKILLS, tmp_path / "skills")
    for args in (["mining/scripts/mining.py", "new", "--type", "exploration", "--id", "M1", "--name", "X",
                  "--start", "2027-01-04", "--save", "m.json"],
                 ["cpm/scripts/cpm.py", "m.json"]):
        done = subprocess.run([sys.executable, str(tmp_path / "skills" / args[0]), *args[1:]], cwd=tmp_path,
                              capture_output=True, text=True)
        assert done.returncode == 0, done.stderr


def test_sync_reports_drift_and_never_deletes_a_foreign_folder(tmp_path):
    for name in sync_skills.CATEGORIES:
        (tmp_path / name / f"one-{name}").mkdir(parents=True)
        (tmp_path / name / f"one-{name}" / "SKILL.md").write_text(name)
    sync_skills.sync(tmp_path)
    assert sync_skills.differences(tmp_path) == []
    (tmp_path / "skills" / "one-core" / "SKILL.md").write_text("edited in the wrong place")
    assert sync_skills.differences(tmp_path) == ["one-core/SKILL.md"]
    shutil.rmtree(tmp_path / "skills")
    (tmp_path / "skills").mkdir()
    (tmp_path / "skills" / "mine.txt").write_text("keep")
    with pytest.raises(SystemExit):
        sync_skills.sync(tmp_path)
    assert (tmp_path / "skills" / "mine.txt").read_text() == "keep"
