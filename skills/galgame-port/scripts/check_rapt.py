"""Read-only RAPT ZIP preflight. Python 3.11+, no extraction or APK code execution."""
import argparse
import csv
import hashlib
import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path


def inspect(apk, manifest=None, prefix="assets/x-game/"):
    if not prefix or not prefix.endswith("/"):
        raise ValueError("prefix must end in /")
    wanted = {}
    if manifest:
        with Path(manifest).open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                name = row["path"]
                digest = (row["sha256"] or "").lower()
                size = int(row["bytes"])
                if (name in wanted or "\\" in name or size < 0
                        or any(s in ("", ".", "..") for s in name.split("/"))
                        or not re.fullmatch("[0-9a-f]{64}", digest)):
                    raise ValueError("invalid or duplicate manifest row")
                wanted[name] = size, digest
        if not wanted:
            raise ValueError("empty manifest")
    issues = {}
    examples = []

    def issue(kind, path):
        issues[kind] = issues.get(kind, 0) + 1
        if len(examples) < 6:
            examples.append([kind, path])

    found = {}
    folded = {}
    verified = 0
    with zipfile.ZipFile(apk) as z:
        for entry in z.infolist():
            if entry.is_dir() or not entry.filename.startswith(prefix):
                continue
            path = entry.filename[len(prefix):]
            if not path.isascii() and not entry.flag_bits & 0x800:
                issue("unflagged_non_ascii", path)
            parts = path.split("/")
            if any(not p.startswith("x-") or p[2:] in ("", ".", "..")
                   or "\\" in p for p in parts):
                issue("unexpected_path", path)
                continue
            key = "/".join(p[2:] for p in parts)
            if key in found:
                issue("duplicate", key)
                continue
            found[key] = entry
            norm = unicodedata.normalize("NFC", key).casefold()
            if norm in folded:
                issue("case_or_nfc_collision", key)
            folded[norm] = key
        if not found:
            issue("empty_prefix", prefix)
        for key, (size, digest) in wanted.items():
            entry = found.get(key)
            if not entry:
                issue("missing", key)
            elif entry.file_size != size:
                issue("size", key)
            else:
                with z.open(entry) as f:
                    if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                        issue("sha256", key)
                    else:
                        verified += 1
    return dict(indexed=len(found), non_ascii=sum(not k.isascii() for k in found),
                requested=len(wanted), verified=verified, issues=issues, examples=examples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk")
    parser.add_argument("--manifest", help="UTF-8 TSV with path, bytes, sha256 headers")
    parser.add_argument("--prefix", default="assets/x-game/")
    args = parser.parse_args()
    try:
        result = inspect(args.apk, args.manifest, args.prefix)
    except (OSError, ValueError, KeyError, TypeError, csv.Error, zipfile.BadZipFile,
            RuntimeError) as e:
        print(str(e), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=True))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    sys.exit(main())
