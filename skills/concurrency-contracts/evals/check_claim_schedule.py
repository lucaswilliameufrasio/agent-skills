"""Local, deterministic illustration of a claim contract and its controls."""

import unittest
from collections import Counter


def run_schedule(*, atomic=True, competitor=True):
    owner = None
    history = []

    def claim(caller):
        nonlocal owner
        history.append(("invoke", caller))
        observed_owner = owner
        history.append(("read", caller))
        yield
        current_owner = owner if atomic else observed_owner
        if current_owner is None:
            owner = caller
            history.append(("accepted", caller))
        else:
            history.append(("conflict", caller))

    first = claim("A")
    next(first)
    if competitor:
        second = claim("B")
        next(second)
    next(first, None)
    if competitor:
        next(second, None)

    history.append(("invoke", "observer"))
    history.append(("observed_owner", owner))
    return history


class ClaimContractTest(unittest.TestCase):
    def check_contract(self, history):
        self.assertEqual(
            history[:4],
            [("invoke", "A"), ("read", "A"), ("invoke", "B"), ("read", "B")],
            "both reads must occur before either claim responds",
        )
        first, second, read_start, read_result = history[4:]
        self.assertEqual({first[1], second[1]}, {"A", "B"})
        self.assertEqual(
            Counter((first[0], second[0])),
            Counter(("accepted", "conflict")),
            "exactly one caller wins",
        )
        winning_caller = first[1] if first[0] == "accepted" else second[1]
        self.assertEqual(read_start, ("invoke", "observer"))
        self.assertEqual(read_result, ("observed_owner", winning_caller))

    def test_overlapping_claims_and_later_read(self):
        self.check_contract(run_schedule())

    def test_broken_write_detected_at_safety_assertion(self):
        with self.assertRaisesRegex(AssertionError, "exactly one caller wins"):
            self.check_contract(run_schedule(atomic=False))

    def test_missing_competitor_detected_before_safety_check(self):
        with self.assertRaisesRegex(AssertionError, "both reads must occur"):
            self.check_contract(run_schedule(competitor=False))


if __name__ == "__main__":
    unittest.main(verbosity=2)
