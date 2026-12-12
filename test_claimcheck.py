import unittest

from claimcheck import check
from examples import CASES


class CheckerExamplesTest(unittest.TestCase):
    def test_three_brief_examples(self):
        for case in CASES:
            with self.subTest(case=case["name"]):
                results = check(case["reference"], case["answer"])
                self.assertEqual(results[-1].verdict, case["expected"])

    def test_opposite_negation_is_flagged(self):
        result = check(
            "Refunds are not available after 30 days.",
            "Refunds are available after 30 days.",
        )
        self.assertEqual(result[0].verdict, "contradicts")


if __name__ == "__main__":
    unittest.main()