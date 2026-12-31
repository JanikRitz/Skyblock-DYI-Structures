import tomllib
import unittest

import pasture_previews
import structure_previews
import village_datapack as village


class VillageDatapackTests(unittest.TestCase):
    def test_generated_files_match_the_layout(self):
        expected = village.outputs()
        for path, text in expected.items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"Run tools/village_datapack.py ({path.name})")
        self.assertEqual(set(village.FUNCTIONS.iterdir()), set(expected))

    def test_progression_requires_the_blocks_of_the_layout(self):
        with pasture_previews.DEFINITIONS.open("rb") as source:
            unlocks = {unlock["id"]: unlock for unlock in tomllib.load(source)["unlock"]}
        self.assertEqual(set(unlocks["village"]["build"]), village.requirements())

    def test_checked_positions_do_not_overlap(self):
        shell = set(village.shell())
        self.assertFalse(shell & (set(village.CLEAR) | {village.BELL, village.DOOR}))
        self.assertFalse(set(village.furniture()) & (shell | set(village.CLEAR)))
        self.assertLessEqual(set(village.furniture()), set(village.INTERIOR))

    def test_preview_shows_the_current_layout(self):
        preview = structure_previews.OUTPUT / "village-preview.html"
        self.assertEqual(preview.read_text(encoding="utf-8"),
                         structure_previews.render_village(structure_previews.village_blocks()),
                         "Run tools/structure_previews.py")


if __name__ == "__main__":
    unittest.main()
