"""Compare stable source IDs to the union of recorded playthroughs. Python 3.11+."""
import argparse
import json
import sys
from pathlib import Path

FIELDS = ("chapters", "choices", "endings", "rows")


def ids(record, field, *, unique=False):
    values = record[field]
    if not isinstance(values, list) or any(
        not isinstance(v, str) or not v.strip() or v != v.strip() for v in values
    ):
        raise ValueError(f"{field}: expected a list of non-blank string IDs")
    result = set(values)
    if unique and (len(result) != len(values) or not result):
        raise ValueError(f"{field}: empty or duplicate source IDs")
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


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("runs", type=Path)
    args = parser.parse_args(argv)
    try:
        result = compare(*(json.loads(p.read_text(encoding="utf-8-sig"))
                           for p in (args.source, args.runs)))
    except (OSError, ValueError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(v["missing"] or v["unexpected"] for v in result.values()))


if __name__ == "__main__":
    sys.exit(main())
