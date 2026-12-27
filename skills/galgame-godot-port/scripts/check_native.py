"""Check synthetic or redacted ordinary-save observations. No game or device I/O."""
import argparse
import json
from pathlib import Path


FIELDS = ("money", "owned", "unlocked", "offered")
SWITCH = {"before", "after_gallery"}
PURCHASE = SWITCH | {"price", "paid", "reloaded"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def state(value, step):
    if type(value) is not dict or value.keys() != set(FIELDS):
        raise ValueError(f"{step}: expected {FIELDS}")
    if type(value["money"]) is not int or value["money"] < 0:
        raise ValueError(f"{step}: invalid balance")
    for key in FIELDS[1:]:
        if type(value[key]) is not bool:
            raise ValueError(f"{step}.{key}: expected boolean")
    return value


def compare(step, expected, observed):
    return [f"{step}.{key}: expected {expected[key]}, observed {observed[key]}"
            for key in FIELDS if expected[key] != observed[key]]


def check(record):
    """Return mismatches. Invalid or inconclusive traces raise ValueError."""
    if type(record) is not dict or record.keys() not in (SWITCH, PURCHASE):
        raise ValueError("expected a complete purchase or isolated switch trace")
    before = state(record["before"], "before")
    after = state(record["after_gallery"], "after_gallery")
    if record.keys() == SWITCH:
        if before["unlocked"]:
            raise ValueError("use a locked ordinary save to test unwanted unlocks")
        return compare("after_gallery", before, after)
    price = record["price"]
    if type(price) is not int or not 0 < price <= before["money"]:
        raise ValueError("expected an affordable positive integer price")
    if before["owned"] or before["unlocked"] or not before["offered"]:
        raise ValueError("expected an unowned, locked item available to buy")
    expected = dict(money=before["money"] - price, owned=True, unlocked=True, offered=False)
    errors = []
    for step in ("paid", "reloaded", "after_gallery"):
        errors.extend(compare(step, expected, state(record[step], step)))
    return errors


def examples():
    start = dict(money=9, owned=False, unlocked=False, offered=True)
    end = dict(money=5, owned=True, unlocked=True, offered=False)
    good = dict(price=4, before=start, paid=end, reloaded=end, after_gallery=end)
    return [
        ("ordinary purchase", good, []),
        ("lost on restart", dict(good, reloaded=dict(end, unlocked=False)),
         ["reloaded.unlocked"]),
        ("isolated gallery", dict(before=start, after_gallery=start), []),
        ("gallery leaked", dict(before=start, after_gallery=dict(start, unlocked=True)),
         ["after_gallery.unlocked"]),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, nargs="?")
    args = parser.parse_args()
    if args.trace is None:
        for name, record, wanted in examples():
            errors = check(record)
            if [error.split(":")[0] for error in errors] != wanted:
                raise RuntimeError(f"unexpected result: {name}")
            print(name, *errors or ["OK"])
        return 0
    try:
        record = json.loads(args.trace.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        errors = check(record)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("\n".join(errors) if errors else "OK: supplied observations only")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
