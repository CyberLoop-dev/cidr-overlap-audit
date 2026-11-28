import unittest

from cidr_overlap_audit.cli import analyze


class AnalyzeTests(unittest.TestCase):
    def test_detects_containment_and_duplicate(self):
        overlaps, errors = analyze(["10.0.0.0/8", "10.1.0.0/16", "10.1.0.0/16"])
        self.assertEqual(errors, [])
        self.assertEqual({item["relation"] for item in overlaps}, {"contains", "duplicate"})

    def test_reports_invalid_entry(self):
        overlaps, errors = analyze(["not-a-network"])
        self.assertEqual(overlaps, [])
        self.assertEqual(errors[0]["line"], 1)


if __name__ == "__main__":
    unittest.main()
