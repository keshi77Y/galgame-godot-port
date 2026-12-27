"""Compare independently specified entry events with four measured Godot traces."""
import argparse
import json
from itertools import zip_longest
from pathlib import Path

MODES = ("carry", "restart")
MOTION = ("on", "off")


def events(value, field):
    if not isinstance(value, list) or not all(
            isinstance(item, str) and item.strip() for item in value):
        raise ValueError(field + " must be a list of nonblank event IDs")
    return value


def check(data):
    """Return the first divergence in each variant. Never infer truth from a trace."""
    if not isinstance(data, dict):
        raise ValueError("expected an object")
    ref, actual = data.get("expected"), data.get("observed")
    if not isinstance(ref, dict) or set(ref) != set(MODES):
        raise ValueError("expected needs carry and restart")
    names = {mode + "_" + motion for mode in MODES for motion in MOTION}
    if not isinstance(actual, dict) or set(actual) != names:
        raise ValueError("record all four entry variants exactly once")
    results = []
    for mode in MODES:
        want = events(ref[mode], mode)
        if not want:
            raise ValueError("include the first dialogue stop as a terminal event")
        for motion in MOTION:
            name = mode + "_" + motion
            got = events(actual[name], name)
            for i, (left, right) in enumerate(zip_longest(want, got)):
                if left != right:
                    results.append(dict(trace=name, index=i, expected=left, observed=right))
                    break
    return results


def example():
    return {
        "expected": {"carry": ["line"], "restart": ["layer", "play", "line"]},
        "observed": {
            "carry_on": ["line"], "carry_off": ["play", "line"],
            "restart_on": ["layer", "line"], "restart_off": ["layer", "play", "line"]
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        if args.trace:
            issues = check(json.loads(args.trace.read_text(encoding="utf-8-sig")))
        else:
            issues = check(example())
            if [r["trace"] for r in issues] != ["carry_off", "restart_on"]:
                raise ValueError("self-test failed")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps({"synthetic": not args.trace, "differences": issues}, ensure_ascii=False))
    return int(bool(args.trace and issues))


if __name__ == "__main__":
    raise SystemExit(main())
