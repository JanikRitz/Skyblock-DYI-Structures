import tomllib
import unittest

import site_datapack
import site_previews
from structure_previews import ROOT


class SiteDatapackTests(unittest.TestCase):
    def test_generated_files_match_the_layouts(self):
        expected = site_datapack.outputs()
        for path, text in expected.items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"Run tools/site_datapack.py ({path.name})")
        for site in site_datapack.SITES:
            self.assertLessEqual(set(site.folder.iterdir()), set(expected))

    def test_progression_requires_the_blocks_of_the_layouts(self):
        unlocks = {}
        for path in (ROOT / "research" / "progression").glob("*.toml"):
            with path.open("rb") as source:
                unlocks |= {unlock["id"]: unlock for unlock in tomllib.load(source).get("unlock", [])}
        for unlock, site in (("beach", site_datapack.BEACH), ("trail_ruins", site_datapack.RUINS)):
            self.assertEqual(set(unlocks[unlock]["build"]), site_datapack.requirements(site))

    def test_previews_show_the_current_layouts(self):
        for path, text in site_previews.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"Run tools/site_previews.py ({path.name})")


if __name__ == "__main__":
    unittest.main()
