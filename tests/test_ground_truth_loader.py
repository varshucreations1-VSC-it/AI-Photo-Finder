
import unittest
from pathlib import Path

from src.face_recognition.ground_truth_loader import load_ground_truth


class TestGroundTruthLoader(unittest.TestCase):

    def test_load_ground_truth(self):
        csv_path = (
            Path(__file__).parent
            / "data"
            / "ground_truth.csv"
        )

        result = load_ground_truth(csv_path)

        self.assertEqual(len(result), 4)

        self.assertEqual(
            result["sample_001.jpg"],
            {"bride": 1, "groom": 0}
        )

        self.assertEqual(
            result["sample_002.jpg"],
            {"bride": 0, "groom": 1}
        )

        self.assertEqual(
            result["sample_003.jpg"],
            {"bride": 1, "groom": 1}
        )

        self.assertEqual(
            result["sample_004.jpg"],
            {"bride": 0, "groom": 0}
        )


if __name__ == "__main__":
    unittest.main()
