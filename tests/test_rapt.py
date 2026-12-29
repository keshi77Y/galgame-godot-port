"""Synthetic RAPT archives only. No game inputs or engine required."""
import csv
import hashlib
import io
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import warnings
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "galgame-port" / "scripts"))
from check_rapt import inspect


class RaptTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.manifest = Path(tmp.name) / "m.tsv"
        with self.manifest.open("w", encoding="utf8", newline="") as f:
            out = csv.writer(f, delimiter="\t")
            out.writerow(["path", "bytes", "sha256"])
            out.writerow(["ui/名／称.png", 2, hashlib.sha256(b"ok").hexdigest()])
        self.entry = "assets/x-game/x-ui/x-名／称.png"

    def pkg(self, *entries):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as out:
            for key, value in entries:
                out.writestr(key, value)
        return data

    def test_fullwidth_slash(self):
        result = inspect(self.pkg((self.entry, b"ok")), self.manifest)
        self.assertEqual(result["verified"], 1)
        self.assertEqual(result["issues"], {})

    def test_unmarked_utf8(self):
        raw = bytearray(self.pkg((self.entry, b"ok")).getvalue())
        for signature, offset in ((b"PK\x03\x04", 6), (b"PK\x01\x02", 8)):
            struct.pack_into("<H", raw, raw.index(signature) + offset, 0)
        result = inspect(io.BytesIO(raw), self.manifest)
        self.assertEqual(result["issues"], {"unflagged_non_ascii": 1, "missing": 1})

    def test_same_length_bad_bytes(self):
        self.assertEqual(inspect(self.pkg((self.entry, b"no")), self.manifest)["issues"], {"sha256": 1})

    def test_names(self):
        key = "assets/x-game/x-A"
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            data = self.pkg((key, b"1"), (key, b"2"), (key.lower(), b"3"),
                            ("assets/x-game/invalid", b""), ("res/Ms.png", b""), ("res/mS.png", b""))
        self.assertEqual(inspect(data)["issues"],
                         {"duplicate": 1, "case_or_nfc_collision": 1, "unexpected_path": 1})

    def test_incomplete_manifest_row(self):
        self.manifest.write_text("path\tbytes\tsha256\nonly.png\t2\n", encoding="utf8")
        with self.assertRaises(ValueError):
            inspect(self.pkg(), self.manifest)

    def test_empty_or_wrong_root(self):
        self.assertEqual(inspect(self.pkg(), self.manifest)["issues"], {"empty_prefix": 1, "missing": 1})


if __name__ == "__main__":
    unittest.main()
