"""Exercise the gallery checker with visibility and timing faults."""
import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "galgame-port" / "scripts"))
import check_gallery as gallery


class GalleryTest(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(gallery.SAMPLE.read_text(encoding="utf-8"))
        self.frames = self.doc["pages"][1]["frames"]

    def test_partial_page_and_ready_page(self):
        result = gallery.audit(self.doc)
        self.assertTrue(result["ok"])
        partial, ready = result["timings"]
        self.assertIsNone(partial["full_grid_us"])
        self.assertEqual([ready[k] for k in ("first_frame_us", "first_tile_us",
                                             "full_grid_us", "max_frame_gap_us")],
                         [15000, 37000, 58000, 22000])

    def test_stale_then_repaired(self):
        example = ROOT / "skills/galgame-port/assets/examples" / "stale-gallery.json"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(gallery.main([str(example)]), 1)
        result = json.loads(output.getvalue())
        self.assertEqual(len(result["issues"]), 1)
        self.assertIn("b frame 1 slot 1", result["issues"][0])
        self.assertEqual(result["timings"][1]["full_grid_us"], 58000)

    def test_wrong_order_with_same_count(self):
        self.frames[-1]["cells"].reverse()
        self.assertFalse(gallery.audit(self.doc)["ok"])

    def test_lost_then_restored(self):
        self.frames.append({"us": 71000, "cells": [None, ["b", "bridge"]]})
        self.frames.append(dict(self.frames[2], us=98000))
        self.assertIn("lost slots [0]", gallery.audit(self.doc)["issues"][0])

    def test_unfinished_last_page(self):
        self.frames.pop()
        self.assertIn("incomplete", gallery.audit(self.doc)["issues"][0])
        self.doc["pages"][-1]["interrupted"] = True
        with self.assertRaises(ValueError):
            gallery.audit(self.doc)

    def test_bad_input(self):
        for bad in (None, [], {}, {"pages": [None]}, {"pages": []}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                gallery.audit(bad)
        for bad in (-1, True, 15000, 14999, 2.1):
            self.frames[1]["us"] = bad
            with self.subTest(us=bad), self.assertRaises(ValueError):
                gallery.audit(self.doc)

    def test_visit_ids_and_shapes(self):
        page = self.doc["pages"][1]
        page["visit"] = "a"
        with self.assertRaises(ValueError):
            gallery.audit(self.doc)
        page["visit"] = "b"
        for cells in ([], [None], [None, ["b"]], [False, None]):
            self.frames[0]["cells"] = cells
            with self.subTest(cells=cells), self.assertRaises(ValueError):
                gallery.audit(self.doc)

    def test_cli_invalid(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(gallery.main([str(ROOT / "README.md")]), 2)


if __name__ == "__main__":
    unittest.main()
