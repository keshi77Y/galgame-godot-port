"""Audit visible gallery slots and report frame timings. Python 3.11+, no SDK."""
import argparse
import json
import sys
from pathlib import Path

SAMPLE = Path(__file__).resolve().parents[1] / "assets" / "gallery.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ident(value):
    return isinstance(value, str) and bool(value.strip())


def audit(doc):
    require(isinstance(doc, dict), "expected an object")
    pages = doc.get("pages")
    require(isinstance(pages, list) and pages, "pages must be a nonempty array")
    seen = set()
    errors, stats = [], []
    for i, page in enumerate(pages):
        at = f"pages[{i}]"
        require(isinstance(page, dict), f"{at}: expected an object")
        key = page.get("visit")
        require(ident(key) and key not in seen, f"{at}: visit must be unique")
        seen.add(key)
        expected = page.get("expected")
        frames = page.get("frames")
        require(isinstance(expected, list) and expected and all(map(ident, expected)),
                f"{at}: expected must list the asset ID for every occupied slot")
        require(isinstance(frames, list) and frames, f"{at}: no frames recorded")
        interrupted = page.get("interrupted", False)
        require(type(interrupted) is bool and (not interrupted or i + 1 < len(pages)),
                f"{at}: interrupted requires a following visit")
        first = ready = None
        last = -1
        longest = None
        drawn = set()
        for j, frame in enumerate(frames):
            pos = f"{key} frame {j}"
            require(isinstance(frame, dict), f"{pos}: expected an object")
            t, cells = frame.get("us"), frame.get("cells")
            require(type(t) is int and t >= 0 and t > last,
                    f"{pos}: us must be nonnegative, strictly increasing integers")
            require(isinstance(cells, list) and len(cells) == len(expected),
                    f"{pos}: record every slot, using null for empty cells")
            if last >= 0:
                longest = max(longest or 0, t - last)
            last = t
            current = set()
            for slot, (want, cell) in enumerate(zip(expected, cells)):
                if cell is None:
                    continue
                require(isinstance(cell, list) and len(cell) == 2 and all(map(ident, cell)),
                        f"{pos} slot {slot}: expected [source_visit, asset_id]")
                if cell != [key, want]:
                    errors.append(f"{pos} slot {slot}: expected {[key, want]!r}, got {cell!r}")
                else:
                    current.add(slot)
            if drawn - current:
                errors.append(f"{pos}: lost slots {sorted(drawn - current)}")
            drawn = current
            if current and first is None:
                first = t
            if len(current) == len(expected) and ready is None:
                ready = t
        if not interrupted and len(drawn) != len(expected):
            errors.append(f"{key}: incomplete final frame, missing slots "
                          f"{sorted(set(range(len(expected))) - drawn)}")
        stats.append(dict(visit=key, first_frame_us=frames[0]["us"], first_tile_us=first,
                          full_grid_us=ready, max_frame_gap_us=longest,
                          interrupted=interrupted))
    return {"ok": not errors, "timings": stats, "issues": errors}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", nargs="?", type=Path, default=SAMPLE)
    args = parser.parse_args(argv)
    try:
        result = audit(json.loads(args.trace.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as exc:
        print(f"invalid gallery trace: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
