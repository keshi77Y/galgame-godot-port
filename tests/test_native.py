import importlib.util
import json
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/galgame-godot-port/scripts/check_native.py"
spec = importlib.util.spec_from_file_location("native", SCRIPT)
native = importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)


class OrdinarySave(unittest.TestCase):
    def setUp(self):
        self.start = dict(money=12, unlocked=False, owned=False, offered=True)
        self.end = dict(money=0, unlocked=True, owned=True, offered=False)
        self.trace = dict(before=self.start, paid=self.end, reloaded=self.end,
                          after_gallery=self.end, price=12)

    def test_exact_balance_and_single_use(self):
        self.assertEqual(native.check(self.trace), [])
        for step in ("paid", "reloaded", "after_gallery"):
            for field, value in self.start.items():
                with self.subTest(step=step, field=field):
                    record = dict(self.trace, **{step: dict(self.end, **{field: value})})
                    errors = native.check(record)
                    self.assertEqual(len(errors), 1)
                    self.assertTrue(errors[0].startswith(f"{step}.{field}:"))

    def test_gallery_must_not_grant_progress(self):
        trace = dict(before=self.start, after_gallery=self.start)
        self.assertEqual(native.check(trace), [])
        trace["after_gallery"] = dict(self.start, unlocked=True)
        self.assertIn("after_gallery.unlocked", native.check(trace)[0])
        with self.assertRaises(ValueError):
            native.check(dict(before=self.end, after_gallery=self.end))

    def test_incomplete_or_inapplicable_evidence(self):
        for price in (13, True, "1", 0, -4):
            with self.assertRaises(ValueError):
                native.check(dict(self.trace, price=price))
        for change in (dict(offered=False), dict(owned=True), dict(unlocked=True),
                       dict(unlocked=0), dict(money=True)):
            with self.assertRaises(ValueError):
                native.check(dict(self.trace, before=dict(self.start, **change)))
        with self.assertRaises(ValueError):
            native.check({k: v for k, v in self.trace.items() if k != "reloaded"})
        with self.assertRaises(ValueError):
            json.loads('{"price":5,"price":2}', object_pairs_hook=native.unique)
