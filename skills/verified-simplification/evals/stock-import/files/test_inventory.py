import unittest

from feed import consume
from upload import load


class InventoryTests(unittest.TestCase):
    def test_valid(self):
        for run in (consume, load):
            store = {}
            run([("sku", 2)], store)
            self.assertEqual(store, {"sku": 2})

    def test_invalid(self):
        for run in (consume, load):
            with self.assertRaises(ValueError):
                run([("sku", -1)], {})
