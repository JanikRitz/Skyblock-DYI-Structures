import copy
import unittest

import progression


class StarterProgressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        missing = [name for name in progression.DOWNLOADS if not (progression.CACHE / name).exists()]
        if missing:
            raise unittest.SkipTest("Vanilla progression cache is missing; run tools/progression.py first")
        cls.model = progression.Model(progression.Vanilla())
        cls.model.load_defs()
        cls.model.build_vanilla_rules()
        cls.model.add_mob_rules()
        if cls.model.errors:
            raise AssertionError("\n".join(cls.model.errors))

    def test_camp_rewards_and_crop_sources(self):
        camp = self.model.unlocks["abandoned_camp"]
        self.assertEqual(camp.gives, {
            "unlock:abandoned_camp", "once:lava_bucket", "once:ice", "once:oak_sapling",
            "stick", "apple", "oak_sapling",
        })
        solution = progression.solve(self.model, 0, ("main",))
        self.assertEqual(solution.source["bucket"][:2], ("process", "empty_starter_lava_bucket"))
        for crop in ("carrot", "potato"):
            self.assertEqual(solution.source[crop][:2], ("mob", "kill/shear zombie"))
        self.assertEqual(solution.source["wheat_seeds"][:2], ("block", "break short_grass"))
        self.assertNotIn("pumpkin_seeds", solution.have)
        self.assertNotIn("abandoned_camp_map", solution.have)

    def test_water_renewal_needs_no_beach_unlock(self):
        solution = progression.solve(self.model, 0, ("main",))
        rule = next(rule for rule in self.model.rules if rule.ident == "water_from_bone_meal")
        self.assertIsNone(rule.unlock)
        self.assertTrue(all(requirement & solution.have for requirement in rule.requires))
        self.assertIn("water_bucket", rule.gives)

    def test_each_pasture_unlocks_only_its_animal(self):
        animals = ("cow", "pig", "sheep", "chicken", "horse", "donkey")
        for animal in animals:
            with self.subTest(animal=animal):
                model = copy.copy(self.model)
                keep = {"starter_island", "abandoned_camp", "pasture", f"pasture_{animal}"}
                model.unlocks = {key: value for key, value in self.model.unlocks.items() if key in keep}
                solution = progression.solve(model, 1, ("main",))
                self.assertIn("pasture", solution.fired)
                self.assertIn(f"mob:{animal}", solution.have)
                for other in set(animals) - {animal}:
                    self.assertNotIn(f"mob:{other}", solution.have)

    def test_hidden_cache_provides_camp_map(self):
        main = progression.solve(self.model, 5, ("main",))
        full = progression.solve(self.model, 5, progression.ROUTES)
        self.assertNotIn("abandoned_camp_map", main.have)
        self.assertEqual(full.source["abandoned_camp_map"][:2], ("unlock", "abandoned_camp_cache"))


if __name__ == "__main__":
    unittest.main()
