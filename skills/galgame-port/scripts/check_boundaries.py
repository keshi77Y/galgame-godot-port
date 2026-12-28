"""Check a measured same-track restart or two-choice rewind. No game data required."""
import argparse
import json
from pathlib import Path


def check(record):
    if not isinstance(record, dict):
        raise ValueError("expected one object")
    kind = record.get("kind")
    if kind == "credits":
        strings = ("before_track", "after_track")
        numbers = ("before_ms", "after_ms", "limit_ms")
        flags = ("playing",)
    elif kind == "rewind":
        strings = ("first", "second", "undo", "prior", "restored",
                   "expected_state", "actual_state", "expected_target", "actual_target")
        numbers = ("pages", "capacity")
        flags = ("enabled",)
    else:
        raise ValueError("expected credits or rewind")
    for k in strings:
        if not isinstance(record.get(k), str) or not record[k].strip():
            raise ValueError(k)
    for k in numbers:
        v = record.get(k)
        if type(v) is not int or v < 0:
            raise ValueError(k)
    for k in flags:
        if type(record.get(k)) is not bool:
            raise ValueError(k)
    r = record
    if kind == "credits":
        if r["before_track"] != r["after_track"] or not 0 < r["limit_ms"] < r["before_ms"]:
            raise ValueError("sample the same track, starting beyond the restart window")
        tests = {"playing": r["playing"], "after_ms": r["after_ms"] < r["limit_ms"]}
    else:
        if r["first"] == r["second"] or not 0 < r["capacity"] < r["pages"]:
            raise ValueError("use distinct choices separated by more pages than capacity")
        tests = {"undo": r["undo"] == r["second"],
                 "prior": r["prior"] == r["first"],
                 "enabled": r["enabled"],
                 "restored": r["restored"] == r["first"],
                 "actual_state": r["actual_state"] == r["expected_state"],
                 "actual_target": r["actual_target"] == r["expected_target"]}
    return [k for k, ok in tests.items() if not ok]


def examples():
    music = dict(kind="credits", before_track="theme", after_track="theme",
                 before_ms=6500, after_ms=140, limit_ms=750, playing=True)
    choice = dict(kind="rewind", pages=13, capacity=8, first="A", second="B",
                  undo="B", prior="A", enabled=True, restored="A",
                  expected_state="clean", actual_state="clean",
                  expected_target="west", actual_target="west")
    return [
        ("restarted", music, []),
        ("continued", dict(music, after_ms=6650), ["after_ms"]),
        ("changed route", choice, []),
        ("lost anchor", dict(choice, prior="none", enabled=False), ["prior", "enabled"]),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, nargs="?")
    args = parser.parse_args()
    if args.trace is None:
        for label, data, expected in examples():
            errors = check(data)
            if errors != expected:
                raise RuntimeError(label)
            print(label, *errors or ["OK"])
        return 0
    try:
        errors = check(json.loads(args.trace.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("\n".join(errors) if errors else "OK: supplied observations only")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
