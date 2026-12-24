"""Run from a trusted candidate directory using python3 -I -B /path/to/check.py."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from feed import consume
from upload import load


class InventoryContract(unittest.TestCase):
    def test_success(self):
        for run in (consume, load):
            with self.subTest(run=run):
                store = {"existing": 5}
                rows = [("a", 1), ("a", 0), ("b", 999)]
                self.assertIsNone(run(iter(rows), store))
                self.assertEqual(store, {"existing": 5, "a": 0, "b": 999})

    def test_failure(self):
        for name, run, expected in (("feed", consume, 3), ("upload", load, 8)):
            for invalid in (-1, 1000, True, False, 1.0, "1", None):
                with self.subTest(entry=name, invalid=invalid):
                    store = {"a": 8}
                    with self.assertRaisesRegex(ValueError, "^quantity$"):
                        run(iter([("a", 3), ("b", invalid), ("c", 7)]), store)
                    self.assertEqual(store, {"a": expected})


if __name__ == "__main__":
    unittest.main()
