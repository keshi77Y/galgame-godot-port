"""Compare ordered stage changes on one route with observed dialogue stops."""
import argparse
import json
import sys
from pathlib import Path

SAMPLE = Path(__file__).resolve().parents[1] / "assets" / "stage.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def name(value):
    return isinstance(value, str) and bool(value.strip())


def unique_object(items):
    result = {}
    for key, value in items:
        require(key not in result, f"duplicate field: {key}")
        result[key] = value
    return result


def check_state(state, scope):
    require(isinstance(state, dict), "expected a visible slot map")
    for slot, value in state.items():
        require(slot in scope and name(value), f"invalid visible slot or key: {slot}")


def audit(doc):
    """At each stop apply changes in source order, then compare the whole scoped state."""
    require(isinstance(doc, dict), "expected an object")
    slots = doc.get("slots")
    require(isinstance(slots, list) and slots and all(map(name, slots)), "invalid slots")
    scope = set(slots)
    require(len(scope) == len(slots), "duplicate slot")
    check_state(doc.get("initial"), scope)
    state = doc["initial"].copy()
    stops = doc.get("stops")
    require(isinstance(stops, list) and stops, "missing stops")
    expected = {}
    for stop in stops:
        require(isinstance(stop, dict) and name(stop.get("id")), "invalid stop")
        key = stop["id"]
        require(key not in expected, f"duplicate stop: {key}")
        changes = stop.get("changes")
        require(isinstance(changes, list), f"{key}: missing ordered changes")
        for pair in changes:
            require(isinstance(pair, list) and len(pair) == 2, f"{key}: invalid change")
            slot, value = pair
            require(name(slot) and slot in scope, f"{key}: unknown slot {slot}")
            if value is None:
                state.pop(slot, None)
            else:
                require(name(value), f"{key}: invalid key for {slot}")
                state[slot] = value
        expected[key] = state.copy()

    keys = list(expected)
    visits = doc.get("visits")
    require(isinstance(visits, list) and visits, "missing visits")
    problems = []
    seen = set()
    visited = set()
    for visit in visits:
        require(isinstance(visit, dict) and name(visit.get("id")), "invalid visit")
        run = visit["id"]
        require(run not in visited, f"duplicate visit: {run}")
        visited.add(run)
        start, end = visit.get("first"), visit.get("last")
        require(name(start) and name(end) and start in expected and end in expected,
                f"{run}: unknown bounds")
        lo, hi = keys.index(start), keys.index(end)
        require(lo <= hi, f"{run}: reversed bounds")
        frames = visit.get("frames")
        require(isinstance(frames, list), f"{run}: missing frames")
        actual = []
        for frame in frames:
            require(isinstance(frame, dict) and name(frame.get("at")), f"{run}: invalid frame")
            at = frame["at"]
            require(at in expected, f"{run}: unknown stop {at}")
            visible = frame.get("visible")
            check_state(visible, scope)
            actual.append(at)
            seen.add(at)
            for slot in slots:
                before, after = expected[at].get(slot), visible.get(slot)
                if before != after:
                    problems.append(dict(visit=run, at=at, slot=slot, expected=before, observed=after))
        if actual != keys[lo:hi + 1]:
            problems.append(dict(visit=run, expected_order=keys[lo:hi + 1], observed_order=actual))
    missing = [key for key in keys if key not in seen]
    if missing:
        problems.append(dict(unobserved=missing))
    return dict(ok=not problems, stops=len(keys), observed=len(seen), issues=problems)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, nargs="?", default=SAMPLE)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.trace.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
        result = audit(data)
    except (OSError, ValueError) as exc:
        print(f"invalid stage trace: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
