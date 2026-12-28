import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "skills/galgame-port/assets/examples/coverage"
SCRIPT = ROOT / "skills/galgame-port/scripts/check_coverage.py"
sys.path.insert(0, str(SCRIPT.parent))
from check_coverage import audit, compare


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.source = json.loads((FIX / "source.json").read_text(encoding="utf8"))
        self.runs = json.loads((FIX / "runs.json").read_text(encoding="utf8"))

    def test_ending_does_not_imply_all_rows(self):
        p = subprocess.run([sys.executable, str(SCRIPT), str(FIX / "source.json"),
                            str(FIX / "runs.json")], capture_output=True, check=False)
        self.assertEqual(p.returncode, 1)
        result = json.loads(p.stdout)
        self.assertEqual(result["endings"]["matched"], 2)
        self.assertEqual(result["rows"]["missing"], ["garden.2"])
        self.assertEqual(result["rows"]["matched"], 3)

    def test_one_additional_visit_completes_union(self):
        self.runs[1]["rows"].extend(["garden.2", "garden.2"])
        out = compare(self.source, self.runs)
        for report in out.values():
            self.assertEqual(report["matched"], report["expected"])
            self.assertFalse(report["missing"] or report["unexpected"])

    def test_equal_counts_can_hide_an_invalid_id(self):
        self.runs[1]["rows"].append("garden.stale")
        result = compare(self.source, self.runs)["rows"]
        self.assertEqual(result["unexpected"], ["garden.stale"])
        self.assertEqual(result["missing"], ["garden.2"])

    def test_reject_malformed_and_duplicate_source(self):
        for value in (None, [], [""], [1], ["X", "X"], "X"):
            source = copy.deepcopy(self.source)
            source["rows"] = value
            with self.assertRaises(ValueError):
                compare(source, self.runs)
        with self.assertRaises(ValueError):
            compare(self.source, [{}])


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.fixture = SCRIPT.parents[1] / "assets" / "scope"
        self.source, self.built, self.runs = [
            json.loads((self.fixture / f"{name}.json").read_text(encoding="utf8"))
            for name in ("source", "compiled", "runs")
        ]

    def test_chapter_can_exist_without_its_choice(self):
        report = audit(self.source, self.built, self.runs)
        self.assertEqual(report["chapters"]["not_compiled"], ["after"])
        self.assertEqual(report["chapters"]["not_observed"], ["02.rain"])
        self.assertEqual(report["choices"]["not_compiled"], ["02.rain/letter"])
        self.assertEqual(report["choices"]["not_observed"], [])
        self.assertEqual(report["options"]["not_observed"], ["01/gate:rain"])

    def test_equal_group_counts_do_not_hide_a_preview(self):
        result = audit(self.source, self.built)["cg_groups"]
        self.assertEqual(result["not_compiled"], ["postbox"])
        self.assertEqual(result["build_only"], ["courtyard-preview"])
        self.assertIsNone(result["observed"])
        self.assertIsNone(result["not_observed"])

    def test_stale_observation_cannot_repair_missing_build(self):
        self.runs[0]["chapters"].extend(["after", "01", "99"])
        r = audit(self.source, self.built, self.runs)["chapters"]
        self.assertEqual(r["outside_build"], ["99", "after"])
        self.assertEqual(r["observed"], 2)
        self.assertEqual(r["not_compiled"], ["after"])

    def test_unimplemented_dimension_is_explicit(self):
        r = audit({"replays": ["a"]}, {"replays": []}, [{"replays": []}])
        self.assertEqual(r["replays"]["not_compiled"], ["a"])
        self.assertEqual(r["replays"]["observed"], 0)

    def test_reject_incomparable_inputs(self):
        for source, built, runs in [
            ({}, {}, None), ({"typo": ["x"]}, {"typo": ["x"]}, None),
            (self.source, {}, None), (self.source, self.built, []),
            (self.source, self.built, [{}]), (self.source, self.built, [None]),
            ({"rows": ["x"]}, {"rows": ["x", "x"]}, None),
        ]:
            with self.assertRaises(ValueError):
                audit(source, built, runs)

    def test_cli_distinguishes_preflight_from_observation(self):
        def cli(*args):
            return subprocess.run([sys.executable, str(SCRIPT), *args],
                                  cwd=self.fixture, capture_output=True, check=False)
        p = cli("source.json", "--compiled", "source.json")
        self.assertEqual(p.returncode, 0)
        self.assertIsNone(json.loads(p.stdout)["chapters"]["observed"])
        p = cli("source.json", "runs.json", "--compiled", "compiled.json")
        self.assertEqual(p.returncode, 1)
        self.assertEqual(json.loads(p.stdout)["endings"]["not_observed"], ["rain"])
        self.assertEqual(cli("source.json", "source.json", "--compiled",
                             "compiled.json").returncode, 2)

    def test_complete_observations_can_repeat(self):
        r = audit(self.source, self.source, [self.source, self.source])
        for report in r.values():
            self.assertEqual(report["observed"], report["expected"])
            self.assertFalse(any(report[k] for k in
                                 ("not_compiled", "not_observed", "build_only", "outside_build")))
