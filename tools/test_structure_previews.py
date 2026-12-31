import unittest
from collections import Counter

import readme_previews
import structure_previews as previews


class StructurePreviewTests(unittest.TestCase):
    def test_camp_uses_template_and_restoration(self):
        initial = previews.camp_template()
        counts = Counter(name for name, _ in initial.values())
        self.assertEqual(counts["dirt"], 46)
        self.assertEqual(counts["grass_block"], 32)
        self.assertEqual(counts["white_wool_stairs"], 18)
        self.assertEqual(counts["red_cushion"], 1)
        self.assertEqual(initial[(2, 2, 3)][1]["lit"], "false")
        restored = previews.restored_camp(initial)
        self.assertEqual(restored[(2, 2, 3)][1]["lit"], "true")
        self.assertEqual(restored[(1, 2, 4)][0], "crafting_table")
        self.assertNotIn((1, 2, 4), initial)
        self.assertEqual(initial[(2, 2, 3)][1]["lit"], "false")
        self.assertEqual(set(restored) - set(initial), {(1, 2, 4)})
        html = previews.render_camp(initial)
        self.assertEqual(html.count('<svg class="iso"'), 4)

    def test_mineshaft_matches_three_checked_slices(self):
        blocks = previews.mineshaft_blocks()
        self.assertEqual(Counter(name for name, _ in blocks.values()), {
            "stone": 47, "oak_fence": 4, "oak_log": 3, "lodestone": 1,
        })
        self.assertEqual(blocks[(0, 0, 0)][0], "lodestone")
        for z in (-1, 0, 1):
            for x in range(-2, 3):
                for y in range(5):
                    if z != 0 and y not in (0, 4) and abs(x) != 2:
                        self.assertNotIn((x, y, z), blocks)
        for x in (-1, 1):
            for y in (1, 2):
                self.assertEqual(blocks[(x, y, 0)][0], "oak_fence")
        html = previews.render_mineshaft(blocks)
        self.assertIn("unchecked", html)
        self.assertIn("both are required", html)
        self.assertEqual(html.count('class="grid mine-grid"'), 3)

    def test_rotation_preserves_camp_geometry_and_states(self):
        initial = previews.camp_template()
        self.assertEqual(previews.rotate_camp_view(previews.rotate_camp_view(initial)), initial)

    def test_readme_images_match_the_blueprints(self):
        for path, text in readme_previews.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, f"Run tools/readme_previews.py ({path.name})")


if __name__ == "__main__":
    unittest.main()
