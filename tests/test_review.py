import json
from pathlib import Path
import unittest

from examples.review import review


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "examples" / "cases.json"
        cls.cases = json.loads(source.read_text(encoding="utf-8"))

    def test_published_cases(self):
        expected = {"A": "RULE_CHANGED", "B": "INCONCLUSIVE",
                    "C": "SUPPORTED_FALSE", "D": "SUPPORTED_TRUE"}
        self.assertEqual(len(self.cases), len(expected))
        self.assertEqual({c["id"]: review(c) for c in self.cases}, expected)

    def test_changed_rule_with_matching_value(self):
        case = dict(self.cases[0], observations={"present_at_end": True, "delivered": True})
        self.assertEqual(review(case), "RULE_CHANGED")

    def test_missing_is_not_false(self):
        case = dict(self.cases[2], observations={"present_at_end": None})
        self.assertEqual(review(case), "INCONCLUSIVE")

    def test_wrong_result_for_correct_rule(self):
        self.assertEqual(review(dict(self.cases[2], reported_result=True)), "RESULT_MISMATCH")

    def test_unknown_question_is_rejected(self):
        with self.assertRaises(KeyError):
            review(dict(self.cases[2], question="other"))

    def test_strings_are_not_booleans(self):
        with self.assertRaises(ValueError):
            review(dict(self.cases[2], observations={"present_at_end": "false"}))


if __name__ == "__main__":
    unittest.main()
