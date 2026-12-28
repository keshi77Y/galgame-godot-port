"""Compare stable source IDs to the union of recorded playthroughs. Python 3.11+."""
import argparse
import json
import sys
from pathlib import Path

FIELDS = ("chapters", "choices", "endings", "rows")


def ids(record, field, *, unique=False, allow_empty=False):
    values = record[field]
    if not isinstance(values, list) or any(
        not isinstance(v, str) or not v.strip() or v != v.strip() for v in values
    ):
        raise ValueError(f"{field}: expected a list of non-blank string IDs")
    result = set(values)
    if unique and (len(result) != len(values) or (not result and not allow_empty)):
        raise ValueError(f"{field}: empty or duplicate inventory IDs")
    return result


def compare(source, runs):
    if not isinstance(source, dict) or set(source) != set(FIELDS):
        raise ValueError(f"expected source fields {FIELDS}")
    if not isinstance(runs, list):
        raise ValueError("runs must be a list")
    expected = {k: ids(source, k, unique=True) for k in FIELDS}
    seen = {k: set() for k in FIELDS}
    for i, run in enumerate(runs):
        if not isinstance(run, dict) or set(run) != set(FIELDS):
            raise ValueError(f"run {i}: expected fields {FIELDS}")
        for k in FIELDS:
            seen[k].update(ids(run, k))
    return {
        k: {
            "expected": len(expected[k]),
            "matched": len(seen[k] & expected[k]),
            "missing": sorted(expected[k] - seen[k]),
            "unexpected": sorted(seen[k] - expected[k]),
        }
        for k in FIELDS
    }


# Keep compare() and the two-argument CLI stable for archived run records.
DIMENSIONS = set(FIELDS) | {"options", "cg_groups", "cg_refs", "replays", "voice", "movies"}


def audit(source, compiled, runs=None):
    """Separate source omissions from gaps in verified runtime observations."""
    if not isinstance(source, dict) or not source or not set(source) <= DIMENSIONS:
        raise ValueError(f"select at least one source field from {sorted(DIMENSIONS)}")
    fields = set(source)
    if not isinstance(compiled, dict) or set(compiled) != fields:
        raise ValueError("compiled fields must match source fields")
    original = {k: ids(source, k, unique=True) for k in source}
    built = {k: ids(compiled, k, unique=True, allow_empty=True) for k in source}
    seen = {k: set() for k in source}
    if runs is not None:
        if not isinstance(runs, list) or not runs:
            raise ValueError("provide a non-empty list of runs or omit the runs file")
        for i, run in enumerate(runs):
            if not isinstance(run, dict) or set(run) != fields:
                raise ValueError(f"run {i}: fields must match source fields")
            for k in source:
                seen[k].update(ids(run, k))
    result = {}
    for k in source:
        want, have, visited = original[k], built[k], seen[k]
        shared = want & have
        result[k] = {
            "expected": len(want),
            "in_build": len(shared),
            "not_compiled": sorted(want - have),
            "build_only": sorted(have - want),
            "observed": None if runs is None else len(shared & visited),
            "not_observed": None if runs is None else sorted(shared - visited),
            "outside_build": None if runs is None else sorted(visited - have),
        }
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="independent expected IDs")
    parser.add_argument("runs", type=Path, nargs="?", help="list of observed ID inventories")
    parser.add_argument("--compiled", type=Path, help="actual build IDs; omit runs for preflight")
    args = parser.parse_args(argv)
    try:
        source = load(args.source)
        if args.compiled is None:
            if args.runs is None:
                raise ValueError("provide runs or --compiled")
            result = compare(source, load(args.runs))
            gaps = ("missing", "unexpected")
        else:
            runs = None if args.runs is None else load(args.runs)
            if args.runs is not None and runs is None:
                raise ValueError("null runs file")
            result = audit(source, load(args.compiled), runs)
            gaps = ("not_compiled", "build_only", "not_observed", "outside_build")
    except (OSError, ValueError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(v[key] for v in result.values() for key in gaps))


if __name__ == "__main__":
    sys.exit(main())
