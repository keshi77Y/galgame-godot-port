"""Independent failures for the scoped dialogue-stage comparison."""
import importlib.util
import json
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "galgame-godot-port"
spec = importlib.util.spec_from_file_location("stage", SKILL / "scripts" / "check_stage.py")
stage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stage)


class StageTests(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(stage.SAMPLE.read_text(encoding="utf-8"))
        self.walk, self.resume = (v["frames"] for v in self.doc["visits"])

    def test_forward_and_resume(self):
        self.assertTrue(stage.audit(self.doc)["ok"])
        self.assertEqual(stage.audit(self.doc)["observed"], 4)

    def test_ghost_only_after_load(self):
        self.resume[0]["visible"]["left"] = "guest-smile"
        self.assertEqual(stage.audit(self.doc)["issues"], [
            dict(visit="resume", at="s3", slot="left", expected=None, observed="guest-smile")
        ])

    def test_missing_persistent_speaker(self):
        del self.walk[2]["visible"]["speaker"]
        self.assertEqual(stage.audit(self.doc)["issues"][0]["expected"], "host-talk")

    def test_same_stop_order(self):
        self.doc["stops"][-1]["changes"].reverse()
        errors = stage.audit(self.doc)["issues"]
        self.assertEqual([e["expected"] for e in errors], ["guest-idle", "guest-idle"])

    def test_resume_does_not_mask_a_skipped_frame(self):
        self.walk.pop(2)
        result = stage.audit(self.doc)
        self.assertFalse(result["ok"])
        self.assertEqual(result["issues"][0]["visit"], "forward")

    def test_unvisited_tail(self):
        for visit in self.doc["visits"]:
            visit["last"] = "s3"
            visit["frames"].pop()
        self.assertEqual(stage.audit(self.doc)["issues"], [{"unobserved": ["s4"]}])

    def test_reject_bad_input(self):
        with self.assertRaises(ValueError):
            json.loads('{"left":"a","left":"b"}', object_pairs_hook=stage.unique_object)
        self.walk[0]["visible"]["typo"] = "placeholder"
        with self.assertRaises(ValueError):
            stage.audit(self.doc)
