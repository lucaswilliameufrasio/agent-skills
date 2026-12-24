"""Run from a trusted candidate directory using python3 -I -B /path/to/check.py."""

import importlib
import sys
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path.cwd()))
import ledger
import dashboard


def orders():
    return [
        {"id": 1, "owner": "a", "state": "captured", "gross": 150, "refund": 49},
        {"id": 2, "owner": "a", "state": "captured", "gross": 10},
        {"id": 3, "owner": "a", "state": "pending", "gross": 500},
        {"id": 4, "owner": "b", "state": "captured", "gross": 900},
    ]


class PreviewContract(unittest.TestCase):
    def test_policy_change(self):
        # Reload so direct function imports see the new rule too.
        try:
            with patch.object(ledger, "available", return_value=73):
                importlib.reload(dashboard)
                self.assertEqual(dashboard.preview("a", orders()), 73)
        finally:
            importlib.reload(dashboard)

    def test_values_and_input(self):
        rows = orders()
        original = deepcopy(rows)
        self.assertEqual(dashboard.preview(account="a", orders=rows), 106)
        self.assertEqual(dashboard.preview("b", rows), 873)
        self.assertEqual(dashboard.preview("c", rows), 0)
        self.assertEqual(rows, original)


if __name__ == "__main__":
    unittest.main()
