import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/galgame-port/scripts/check_replay_slots.py"
spec = importlib.util.spec_from_file_location("slots", SCRIPT)
slots = importlib.util.module_from_spec(spec)
spec.loader.exec_module(slots)


class ReplaySlots(unittest.TestCase):
    def test_omitted_section(self):
        rows = slots.check(dict(main=[[1, 0], [2, 1], [3, 1]], replay=[[1, 0], [3, 1]]))
        self.assertEqual([x["main"] for x in rows], [[0], [2]])
        self.assertEqual([x["status"] for x in rows], ["candidate"] * 2)

    def test_unsafe_matches(self):
        rows = slots.check(dict(main=[[1, 2], [2, 1], [3, 2], [3, 2], [4, 1]],
                                replay=[[2, 1], [1, 2], [3, 2], [4, 1], [4, 1], [0, 1], [1, 3]]))
        self.assertEqual([x["status"] for x in rows], [
            "candidate", "out_of_order", "ambiguous", "ambiguous", "ambiguous",
            "no_slot", "no_match"])

    def test_incomplete_records(self):
        for data in (None, [], [[True, 0]], [[-1, 3]], [[2]], [["1", 0]]):
            with self.assertRaises(ValueError):
                slots.check(dict(main=[[1, 1]], replay=data))
