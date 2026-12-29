from pathlib import Path
from xml.dom import minidom

import pytest

pytest.importorskip("fontTools")

import make_readme_art  # noqa: E402
import pm  # noqa: E402
from conftest import REPO  # noqa: E402

ART = Path(REPO) / "assets" / "readme"


def test_skill_map_lists_every_skill():
    listed = [name for names in make_readme_art.taxonomy().values() for name in names]
    assert len(listed) == 58 and set(pm.COMMANDS) <= set(listed)


def test_a_character_the_font_lacks_is_named():
    from readme_canvas import Canvas
    with pytest.raises(ValueError, match="no glyph"):
        Canvas(100, 100, "#fff", "t").measure("\u4e2d", 10)


def test_committed_pictures_match_the_generator(tmp_path):
    readme = (Path(REPO) / "README.md").read_text(encoding="utf-8")
    for made in make_readme_art.build(tmp_path):
        committed = ART / made.name
        assert committed.read_text(encoding="utf-8") == made.read_text(encoding="utf-8"), \
            f"{made.name} is stale: run python scripts/make_readme_art.py"
        assert minidom.parse(str(committed)).getElementsByTagName("title")
        assert f"assets/readme/{made.name}" in readme
