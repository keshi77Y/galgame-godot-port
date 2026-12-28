"""Check fixed-focus A/B/A costume traces, using independent decoded references."""
import argparse
import json
from pathlib import Path


def check(trace):
    failures = []
    if not isinstance(trace, dict) or set(trace) != {"standard", "near"}:
        raise ValueError("both standard and near observations required")
    for framing in ("standard", "near"):
        row = trace[framing]
        for key, count in (("expected", 2), ("texture", 3), ("region", 3)):
            items = row.get(key) if isinstance(row, dict) else None
            if (not isinstance(items, list) or len(items) != count or
                    not all(isinstance(x, str) and x.strip() for x in items)):
                raise ValueError(f"{framing}.{key} needs {count} nonempty identifiers")
        a, b = row["expected"]
        if a == b:
            raise ValueError("choose visually distinct references")
        for step, (got, ref) in enumerate(zip(row["texture"], [a, b, a])):
            if got != ref:
                failures.append(f"{framing}.texture[{step}]")
        original, changed, restored = row["region"]
        if changed == original:
            failures.append(f"{framing}.unchanged")
        if restored != original:
            failures.append(f"{framing}.restore")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", nargs="?", type=Path)
    args = parser.parse_args()
    if args.trace is None:
        good = dict(expected=["a", "b"], texture=["a", "b", "a"], region=["x", "y", "x"])
        stale = dict(good, texture=["b", "b", "b"], region=["y", "y", "y"])
        print("Synthetic stale preview", check(dict(standard=good, near=stale)))
        return 0
    try:
        errors = check(json.loads(args.trace.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(errors or "OK for supplied observations")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
