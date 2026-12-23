import unittest
from src.toolkit import ROOT, companies, load_jsonl, score, validate

class ToolkitTests(unittest.TestCase):
    def test_dataset(self):
        self.assertTrue(validate(load_jsonl(ROOT/"datasets/annotation-demo.jsonl"))["valid"])
    def test_bad_rows(self):
        report = validate([{"id":"a","text":"ok","label":"neutral"},{"id":"a","text":"","label":"maybe"},[]])
        self.assertFalse(report["valid"])
        self.assertEqual(len(report["errors"]),4)
    def test_score(self):
        self.assertEqual(score(load_jsonl(ROOT/"datasets/evaluation-demo.jsonl"))["mean_total_out_of_8"],5)
    def test_invalid_score(self):
        with self.assertRaises(ValueError): score([{"id":"x","scores":{}}])
    def test_directory(self):
        self.assertEqual(len(companies("")),20)
        self.assertTrue(companies("annotation"))
if __name__ == "__main__":
    unittest.main()
