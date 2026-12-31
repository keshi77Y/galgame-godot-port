"""Inspect a signed base APK's potential direct-read ranges. No extraction or signature test."""
import argparse
import json
import struct
import zipfile
from pathlib import Path


def inspect(apk, prefix, minimum):
    rows = []
    with zipfile.ZipFile(apk) as z, apk.open("rb") as raw:
        items = sorted(z.infolist(), key=lambda i: i.header_offset)
        seen = set()
        for i, item in enumerate(items):
            name = item.filename
            if name in seen:
                raise ValueError("Duplicate archive entry")
            seen.add(name)
            if item.is_dir() or not name.startswith(prefix) or item.file_size < minimum:
                continue
            raw.seek(item.header_offset)
            signature, _, flags, method, _, _, _, _, _, length, extra = struct.unpack(
                "<4s5H3I2H", raw.read(30))
            local = raw.read(length).decode("utf-8" if flags & 2048 else "cp437")
            if (signature != b"PK\x03\x04" or local != name or method != item.compress_type
                    or flags != item.flag_bits):
                raise ValueError("Local and central headers disagree")
            start = raw.tell() + extra
            end = start + item.compress_size
            upper = items[i + 1].header_offset if i + 1 < len(items) else z.start_dir
            if end > upper:
                raise ValueError("Entry extends past its physical range")
            stored = method == zipfile.ZIP_STORED and not flags & 1 and item.file_size == item.compress_size
            rows.append(dict(name=name, stored=stored, start=start, end_exclusive=end,
                             bytes=item.file_size, crosses_2g=start < 2**31 < end,
                             page_prefix=[start % p for p in (4096, 16384)]))
    if not rows:
        raise ValueError("No matching assets")
    return dict(entries=rows, candidate_bytes=sum(r["bytes"] for r in rows if r["stored"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("--prefix", default="assets/")
    parser.add_argument("--min-mib", default=20, type=int)
    parser.add_argument("--require-alignment", type=int, choices=(4096, 16384),
                        help="Fail on any selected compressed, encrypted or misaligned entry")
    args = parser.parse_args()
    if args.min_mib < 0:
        parser.error("Expected nonnegative --min-mib")
    report = inspect(args.apk, args.prefix, args.min_mib << 20)
    if args.require_alignment:
        report["alignment_bytes"] = args.require_alignment
        report["failed_entries"] = [
            row["name"] for row in report["entries"]
            if not row["stored"] or row["start"] % args.require_alignment
        ]
    print(json.dumps(report, indent=2))
    if report.get("failed_entries"):
        raise SystemExit(1)
