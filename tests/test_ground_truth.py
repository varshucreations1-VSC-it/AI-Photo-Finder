
import csv
import unittest
from pathlib import Path


class TestGroundTruthDataset(unittest.TestCase):

    def test_ground_truth_csv(self):
        csv_path = (
            Path(__file__).parent
            / "data"
            / "ground_truth.csv"
        )

        self.assertTrue(
            csv_path.exists(),
            "ground_truth.csv file is missing"
        )

        with open(csv_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            expected_columns = {
                "filename",
                "bride_present",
                "groom_present"
            }

            self.assertEqual(
                set(reader.fieldnames or []),
                expected_columns
            )

            rows = list(reader)

            self.assertGreater(len(rows), 0)

            for row in rows:
                self.assertTrue(row["filename"].strip())
                self.assertIn(row["bride_present"], ["0", "1"])
                self.assertIn(row["groom_present"], ["0", "1"])


if __name__ == "__main__":
    unittest.main()
