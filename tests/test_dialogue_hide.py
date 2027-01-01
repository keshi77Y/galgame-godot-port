import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/galgame-port"
spec = importlib.util.spec_from_file_location("hide", ROOT / "scripts/check_dialogue_hide.py")
hide = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hide)


class HideTests(unittest.TestCase):
    def setUp(self):
        self.trace = json.loads((ROOT / "assets/examples/dialogue-hide.json").read_bytes())

    def test_independent_modes(self):
        self.assertEqual(hide.check(self.trace), [])

    def test_repeated_line_still_advances(self):
        self.trace["replay"]["restored"]["count"] += 1
        self.assertEqual(hide.check(self.trace), ["replay.restored: count changed"])

    def test_transient_changes_and_toolbar_only(self):
        self.trace["story"]["hidden"].update(visible=True, message="c", save="other")
        self.assertEqual(len(hide.check(self.trace)), 3)

    def test_reject_missing_and_ambiguous_data(self):
        with self.assertRaises(ValueError):
            hide.check({"story": self.trace["story"]})
        with self.assertRaises(ValueError):
            json.loads('{"count":0,"count":1}', object_pairs_hook=hide.unique)
        self.trace["replay"]["hidden"]["count"] = True
        with self.assertRaises(ValueError):
            hide.check(self.trace)
