import unittest
from supportlens.triage import classify

class TriageTests(unittest.TestCase):
    def test_performance(self):
        result = classify("Slow page", "Latency increased")
        self.assertEqual(result.category, "performance")
        self.assertTrue(result.review_required)
        self.assertEqual(result.evidence, ("latency", "slow"))

    def test_conflict(self):
        self.assertIsNone(classify("Crash and timeout").category)

    def test_unknown(self):
        self.assertIsNone(classify("Hello").category)

    def test_security_review(self):
        result = classify("Unauthorized access")
        self.assertEqual(result.category, "security")
        self.assertTrue(result.review_required)

    def test_word_boundary(self):
        self.assertIsNone(classify("slowly").category)

    def test_length(self):
        with self.assertRaises(ValueError):
            classify("x" * 20001)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            classify(None)

if __name__ == "__main__":
    unittest.main()
