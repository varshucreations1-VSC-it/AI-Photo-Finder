
import json
import tempfile
import unittest
from pathlib import Path

from src.face_recognition.accuracy_report import save_accuracy_report


class TestAccuracyReport(unittest.TestCase):

    def test_save_accuracy_report(self):
        results = {
            "bride": {
                "accuracy": 1.0,
                "precision": 1.0,
                "recall": 1.0,
                "f1_score": 1.0
            },
            "groom": {
                "accuracy": 0.75,
                "precision": 1.0,
                "recall": 0.5,
                "f1_score": 0.6667
            }
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "accuracy_report.json"

            saved_path = save_accuracy_report(results, report_path)

            self.assertTrue(saved_path.exists())

            with open(saved_path, encoding="utf-8") as file:
                report = json.load(file)

            self.assertEqual(report["project"], "AI Photo Finder")
            self.assertEqual(report["results"], results)


if __name__ == "__main__":
    unittest.main()
