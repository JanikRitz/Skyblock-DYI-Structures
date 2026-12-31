import unittest

import pasture_datapack


class PastureDatapackTests(unittest.TestCase):
    def test_generated_files_match_the_layouts(self):
        expected = pasture_datapack.outputs()
        for path, text in expected.items():
            self.assertEqual(path.read_text(encoding="utf-8"), text,
                             f"Run tools/pasture_datapack.py ({path.name})")
        for folder in {path.parent for path in expected if path.parent.name in ("generated", "pasture")}:
            self.assertLessEqual(set(folder.iterdir()), set(expected))


if __name__ == "__main__":
    unittest.main()
