
import unittest

from src.face_recognition.prediction_validator import validate_prediction_data


class TestPredictionValidator(unittest.TestCase):

    def test_valid_predictions(self):
        ground_truth = {
            "photo1.jpg": {"bride": 1, "groom": 0},
            "photo2.jpg": {"bride": 0, "groom": 1}
        }

        predictions = {
            "photo1.jpg": {"bride": 1, "groom": 0},
            "photo2.jpg": {"bride": 0, "groom": 1}
        }

        self.assertTrue(
            validate_prediction_data(ground_truth, predictions)
        )

    def test_missing_prediction(self):
        ground_truth = {
            "photo1.jpg": {"bride": 1, "groom": 0}
        }

        predictions = {}

        with self.assertRaises(ValueError):
            validate_prediction_data(ground_truth, predictions)

    def test_invalid_label(self):
        ground_truth = {
            "photo1.jpg": {"bride": 1, "groom": 0}
        }

        predictions = {
            "photo1.jpg": {"bride": 2, "groom": 0}
        }

        with self.assertRaises(ValueError):
            validate_prediction_data(ground_truth, predictions)


if __name__ == "__main__":
    unittest.main()
