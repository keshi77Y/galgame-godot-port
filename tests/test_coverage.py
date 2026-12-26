import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "examples/coverage"
SCRIPT = ROOT / "skills/galgame-godot-port/scripts/check_coverage.py"
sys.path.insert(0, str(SCRIPT.parent))
from check_coverage import compare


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
