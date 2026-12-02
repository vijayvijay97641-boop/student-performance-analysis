import unittest
from pathlib import Path

class TestAnalysisOutputs(unittest.TestCase):

    def test_python_script_exists(self):
        self.assertTrue(Path("src/analyze.py").exists())

    def test_r_script_exists(self):
        self.assertTrue(Path("src/analyze.R").exists())

    def test_analysis_results_exist(self):
        self.assertTrue(Path("reports/analysis_results.csv").exists())

    def test_python_summary_exists(self):
        self.assertTrue(Path("reports/analysis_summary.txt").exists())

    def test_r_summary_exists(self):
        self.assertTrue(Path("reports/R_analysis_summary.txt").exists())


if __name__ == "__main__":
    unittest.main() 