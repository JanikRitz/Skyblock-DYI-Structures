import copy
import unittest
from collections import Counter

import pasture_previews as previews


class PastureBlueprintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pastures = previews.load_pastures()

    def test_shared_structure_and_trough_boundaries(self):
        blocks = previews.common_blocks()
        counts = Counter(block for block, _ in blocks.values())
        self.assertEqual(counts, {
            "pasture_floor": 8, "support": 21, "waterlogged_oak_stairs": 1,
            "trough_trapdoor": 2, "oak_fence": 14, "oak_fence_gate": 2,
        })
        self.assertEqual(previews.FLOOR, {(x, 0, z) for x in range(2) for z in range(4)})
        self.assertEqual(previews.GATES, {(0, 1, 4), (1, 1, 4)})
        self.assertEqual(blocks[(3, 1, 1)], (
            "waterlogged_oak_stairs", "facing=east,half=bottom,shape=straight,waterlogged=true",
        ))
        self.assertEqual(blocks[(2, 1, 1)], ("oak_fence", "waterlogged=false"))
        self.assertEqual(blocks[(3, 0, 1)][0], "support")
        self.assertNotIn((4, 1, 1), blocks)
        self.assertEqual(blocks[(3, 1, 0)], ("trough_trapdoor", "facing=north,open=true"))
        self.assertEqual(blocks[(3, 1, 2)], ("trough_trapdoor", "facing=south,open=true"))
        for x, _, z in previews.FLOOR:
            for y in (1, 2):
                self.assertNotIn((x, y, z), blocks)

    def test_features_match_requirements_and_have_distinct_slots(self):
        previews.validate(self.pastures)
        signatures = []
        expected = {
            "cow": {"hay_block": 1, "oak_fence": 1, "oak_slab": 2},
            "pig": {"composter": 1, "oak_trapdoor": 1},
            "sheep": {"oak_fence": 2, "white_wool_stairs": 2},
            "chicken": {"oak_trapdoor": 1, "oak_fence": 1, "oak_slab": 2},
            "horse": {"oak_log": 4, "oak_fence": 2},
            "donkey": {"chest": 1, "oak_log": 1, "oak_fence": 1},
        }
        for unlock in self.pastures:
            animal = unlock["id"].removeprefix("pasture_")
            self.assertEqual(Counter(d["block"] for d in unlock["decoration"]), expected[animal])
            blocks = previews.blocks_for(unlock)
            signatures.append(tuple(blocks.get(pos, ("air", "")) for pos in sorted(previews.FEATURE_SLOTS)))
            for x, _, z in previews.FLOOR:
                for y in (1, 2):
                    self.assertNotIn((x, y, z), blocks)
        self.assertEqual(len(signatures), len(set(signatures)))
        for unlock in self.pastures:
            materials = dict((name, count) for count, name in previews.material_list(previews.blocks_for(unlock)))
            extra = int(unlock["id"] in {"pasture_pig", "pasture_chicken"})
            self.assertEqual(materials["Oak trapdoor"], 2 + extra)
            self.assertEqual(materials["Waterlogged oak stairs"], 1)
            self.assertEqual(materials["Water source placement"], 1)

    def test_rejects_mismatched_requirements_and_overlapping_features(self):
        pastures = copy.deepcopy(self.pastures)
        pastures[0]["build"].remove("hay_block")
        with self.assertRaisesRegex(ValueError, "requirements"):
            previews.validate(pastures)
        pastures = copy.deepcopy(self.pastures)
        pastures[1]["build"].remove("oak_stairs")
        with self.assertRaisesRegex(ValueError, "requirements"):
            previews.validate(pastures)
        pastures = copy.deepcopy(self.pastures)
        pastures[0]["decoration"].append(pastures[0]["decoration"][0])
        with self.assertRaisesRegex(ValueError, "duplicate feature position"):
            previews.validate(pastures)

    def test_generated_preview_is_current(self):
        html = previews.render(self.pastures)
        self.assertEqual(previews.OUTPUT.read_text(encoding="utf-8"), html)
        self.assertEqual(html.count('<section class="pen"'), 6)
        self.assertEqual(html.count('class="grid"'), 18)


if __name__ == "__main__":
    unittest.main()
