import unittest

from dashboard import recent


class DashboardTests(unittest.TestCase):
    def test_recent(self):
        orders = [{"id": 1, "owner": "a"}, {"id": 2, "owner": "b"}]
        self.assertEqual(recent("a", orders), [1])
