"""Check redacted observations from one dialogue hide/restore cycle in each mode."""
import argparse
import json
from pathlib import Path

PHASES = ("before", "hidden", "restored")
MODES = ("story", "replay")


def unique(items):
    obj = {}
    for key, value in items:
        if key in obj:
            raise ValueError(f"duplicate field {key}")
        obj[key] = value
    return obj


def check(trace):
    if type(trace) is not dict or set(trace) != set(MODES):
        raise ValueError("expected story and replay")
    errors = []
    for mode in MODES:
        steps = trace[mode]
        if type(steps) is not dict or set(steps) != set(PHASES):
            raise ValueError(f"{mode}: expected before, hidden and restored")
        for stage in PHASES:
            state = steps[stage]
            where = f"{mode}.{stage}"
            if type(state) is not dict or set(state) != {"visible", "message", "count", "save"}:
                raise ValueError(f"{where}: expected visible, message, count, save")
            if type(state["visible"]) is not bool:
                raise ValueError(f"{where}: visibility must be boolean")
            if type(state["count"]) is not int or state["count"] < 0:
                raise ValueError(f"{where}: expected nonnegative message counter")
            for key in ("message", "save"):
                if type(state[key]) is not str or not state[key].strip():
                    raise ValueError(f"{where}: missing {key} token")
            if state["visible"] != (stage != "hidden"):
                errors.append(f"{where}: unexpected dialogue visibility")
            for key in ("message", "count", "save"):
                if state[key] != steps["before"][key]:
                    errors.append(f"{where}: {key} changed")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    try:
        issues = check(json.loads(args.trace.read_text(encoding="utf-8-sig"), object_pairs_hook=unique))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"issues": issues}))
    raise SystemExit(int(bool(issues)))
