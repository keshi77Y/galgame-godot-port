"""Synthetic archives for the optional direct-mapping check."""
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "skills/galgame-port/scripts/check_apk_slices.py"


class ApkSlices(unittest.TestCase):
    def check(self, offset, alignment=None, compressed=False, expected=0):
        with tempfile.TemporaryDirectory() as temp:
            apk = Path(temp) / "test.apk"
            item = zipfile.ZipInfo("assets/game/volume.bin")
            size = offset - 30 - len(item.filename) - 4
            item.extra = b"\xfe\xca" + size.to_bytes(2, "little") + bytes(size)
            if compressed:
                item.compress_type = zipfile.ZIP_DEFLATED
            with zipfile.ZipFile(apk, "w") as z:
                z.writestr(item, b"synthetic data")
                # Keep padding only in the local header.
                item.extra = b""
                z.writestr("assets/other", b"unrelated")
            cmd = [sys.executable, str(TOOL), str(apk), "--min-mib", "0",
                   "--prefix", "assets/game/"]
            if alignment:
                cmd.extend(["--require-alignment", str(alignment)])
            result = subprocess.run(cmd, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, expected, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(len(report["entries"]), 1)
            self.assertEqual(report["entries"][0]["start"], offset)
            return report

    def test_default_still_reports_page_prefix(self):
        report = self.check(4100)
        self.assertNotIn("failed_entries", report)
        self.assertEqual(report["entries"][0]["page_prefix"], [4, 4100])

    def test_alignment_depends_on_requested_page(self):
        self.assertEqual(self.check(4096, 4096)["failed_entries"], [])
        self.assertEqual(self.check(4096, 16384, expected=1)["failed_entries"],
                         ["assets/game/volume.bin"])
        self.assertEqual(self.check(16384, 16384)["failed_entries"], [])

    def test_aligned_compressed_entry_is_rejected(self):
        report = self.check(16384, 16384, compressed=True, expected=1)
        self.assertEqual(report["candidate_bytes"], 0)
        self.assertEqual(report["failed_entries"], ["assets/game/volume.bin"])
