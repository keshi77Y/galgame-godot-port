import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/galgame-godot-port/scripts/check_entry.py"
spec = importlib.util.spec_from_file_location("entry", SCRIPT)
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)


class EntryVariants(unittest.TestCase):
    def setUp(self):
        self.case = entry.example()
        self.obs = self.case["observed"]

    def test_insertion_without_moving_the_prefix_boundary(self):
        self.assertEqual(entry.check(self.case), [
            dict(trace="carry_off", index=0, expected="line", observed="play"),
            dict(trace="restart_on", index=1, expected="play", observed="line"),
        ])
        self.obs["carry_off"] = ["line"]
        self.obs["restart_on"] = ["layer", "play", "line"]
        self.assertEqual(entry.check(self.case), [])

    def test_repeated_and_truncated_events(self):
        self.obs["carry_on"] += ["line"]
        self.obs["restart_off"] = []
        issues = entry.check(self.case)
        self.assertEqual(issues[0], dict(trace="carry_on", index=1, expected=None, observed="line"))
        self.assertEqual(issues[-1], dict(trace="restart_off", index=0, expected="layer", observed=None))

    def test_missing_sample_is_not_a_pass(self):
        for bad in [None, "line", [False], [" "]]:
            self.obs["carry_on"] = bad
            with self.assertRaises(ValueError):
                entry.check(self.case)
        del self.obs["carry_on"]
        with self.assertRaises(ValueError):
            entry.check(self.case)

    def test_changed_order_is_detected(self):
        self.obs["restart_off"] = ["play", "layer", "line"]
        self.assertEqual(entry.check(self.case)[-1]["index"], 0)
