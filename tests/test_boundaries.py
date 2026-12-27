import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/galgame-godot-port/scripts/check_boundaries.py"
spec = importlib.util.spec_from_file_location("boundaries", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class Boundaries(unittest.TestCase):
    def setUp(self):
        self.music = mod.examples()[0][1]
        self.branch = mod.examples()[2][1]

    def test_examples_and_missing_fields(self):
        for label, record, expected in mod.examples():
            self.assertEqual(mod.check(record), expected, label)
            for k in record:
                partial = record.copy()
                del partial[k]
                with self.assertRaises(ValueError, msg=k):
                    mod.check(partial)

    def test_stalled_music_and_exact_limit(self):
        r = dict(self.music, after_ms=self.music["limit_ms"], playing=False)
        self.assertEqual(mod.check(r), ["playing", "after_ms"])

    def test_intermediate_and_final_state(self):
        for k in ("undo", "prior", "restored", "actual_state", "actual_target"):
            self.assertEqual(mod.check(dict(self.branch, **{k: "wrong"})), [k])

    def test_reject_inconclusive_samples(self):
        for r in (dict(self.music, before_ms=200), dict(self.music, after_ms=-1),
                  dict(self.music, after_track="other"), dict(self.music, playing=1),
                  dict(self.branch, pages=8), dict(self.branch, pages=True),
                  dict(self.branch, second="A"), dict(self.branch, actual_state="")):
            with self.assertRaises(ValueError):
                mod.check(r)
