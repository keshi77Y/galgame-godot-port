"""Review raw (voice slot, character) pairs without reading or rewriting dialogue."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path


def check(record):
    if not isinstance(record, dict) or set(record) != {"main", "replay"}:
        raise ValueError("Supply main and replay arrays")

    def rows(label):
        data = record[label]
        if not isinstance(data, list) or not data:
            raise ValueError(f"Empty or invalid {label}")
        for i, pair in enumerate(data):
            if (not isinstance(pair, list) or len(pair) != 2
                    or any(type(v) is not int or v < 0 for v in pair)):
                raise ValueError(f"Invalid {label} row {i}")
            yield tuple(pair)

    positions = defaultdict(list)
    for i, key in enumerate(rows("main")):
        positions[key].append(i)
    replay = list(rows("replay"))
    counts = Counter(replay)
    previous = -1
    result = []
    for i, key in enumerate(replay):
        candidates = positions.get(key, [])
        if not key[0]:
            status = "no_slot"
        elif not candidates:
            status = "no_match"
        elif len(candidates) != 1 or counts[key] != 1:
            status = "ambiguous"
        elif candidates[0] <= previous:
            status = "out_of_order"
        else:
            previous = candidates[0]
            status = "candidate"
        result.append(dict(replay=i, main=candidates, status=status))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?")
    args = parser.parse_args()
    sample = {"main": [[21, 2], [22, 3], [23, 1], [24, 2], [24, 2]],
              "replay": [[21, 2], [23, 1], [24, 2], [0, 2]]}
    report = check(json.loads(args.file.read_bytes()) if args.file else sample)
    print(json.dumps(report, indent=2))
    if args.file and any(row["status"] != "candidate" for row in report):
        raise SystemExit(1)
