import runpy
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "skills/galgame-godot-port/scripts/check_outfit.py"
check = runpy.run_path(str(path))["check"]


class Outfit(unittest.TestCase):
    def setUp(self):
        self.good = dict(expected=["A", "B"], texture=["A", "B", "A"], region=["x", "y", "x"])

    def test_return_and_stale_preview(self):
        self.assertEqual(check(dict(standard=self.good, near=self.good)), [])
        stale = dict(self.good, texture=["B"]*3, region=["y"]*3)
        self.assertEqual(check(dict(standard=self.good, near=stale)),
                         ["near.texture[0]", "near.texture[2]", "near.unchanged"])

    def test_screen_and_texture_are_independent(self):
        wrong = dict(self.good, texture=["A"]*3)
        focus = dict(self.good, region=["p", "q", "q"])
        self.assertEqual(check(dict(standard=wrong, near=focus)),
                         ["standard.texture[1]", "near.restore"])

    def test_reject_ambiguous_inputs(self):
        for row in (None, {}, dict(self.good, expected=["a", "a"]),
                    dict(self.good, region=["x", None, "x"]), dict(self.good, texture="ABA")):
            with self.assertRaises(ValueError):
                check(dict(standard=self.good, near=row))
        with self.assertRaises(ValueError):
            check(dict(standard=self.good))
