import unittest

from src.query_classifier import classify_query


class TestQueryClassifier(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(classify_query(""), "unknown")

    def test_whitespace(self):
        self.assertEqual(classify_query("   \t\n  "), "unknown")

    def test_typo_whar_becomes_faq(self):
        self.assertEqual(classify_query("whar are your business hours?"), "faq")

    def test_support_login(self):
        self.assertEqual(classify_query("I can't login to my account"), "support_issue")

    def test_support_billing(self):
        self.assertEqual(classify_query("I was charged twice for my subscription"), "support_issue")

    def test_complex_why(self):
        self.assertEqual(classify_query("Why was I charged twice last month?"), "complex_reasoning")

    def test_ambiguous_short_returns_unknown(self):
        self.assertEqual(classify_query("Something is wrong"), "unknown")

    def test_question_without_question_mark(self):
        # 'why' is treated as a strong complex reasoning signal in the current rules
        self.assertEqual(classify_query("why is my account locked"), "complex_reasoning")

    def test_long_query_is_complex(self):
        long_q = "Explain the trade-offs between using method A and method B for optimizing memory and CPU usage in a multi-tenant environment where workloads fluctuate and latency matters"
        self.assertEqual(classify_query(long_q), "complex_reasoning")

    def test_tie_scores_returns_unknown(self):
        # 'invoice' (support weight 1) and 'hours' (faq weight 1) produce a tie -> unknown
        self.assertEqual(classify_query("invoice hours"), "unknown")


if __name__ == "__main__":
    unittest.main()
