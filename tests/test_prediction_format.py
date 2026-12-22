
import unittest


def validate_predictions(predictions):
    if not isinstance(predictions, dict):
        raise ValueError("Predictions must be a dictionary.")

    for filename, result in predictions.items():
        if not filename:
            raise ValueError("Filename cannot be empty.")

        if not isinstance(result, dict):
            raise ValueError(f"Invalid prediction for {filename}")

        if set(result) != {"bride", "groom"}:
            raise ValueError(f"Missing bride or groom prediction for {filename}")

        for person in ("bride", "groom"):
            if result[person] not in (0, 1):
                raise ValueError(f"Invalid {person} label for {filename}")

    return True


class TestPredictionFormat(unittest.TestCase):

    def test_valid_predictions(self):
        predictions = {
            "photo1.jpg": {"bride": 1, "groom": 0},
            "photo2.jpg": {"bride": 0, "groom": 1}
        }

        self.assertTrue(validate_predictions(predictions))

    def test_invalid_prediction(self):
        predictions = {
            "photo1.jpg": {"bride": 1}
        }

        with self.assertRaises(ValueError):
            validate_predictions(predictions)


if __name__ == "__main__":
    unittest.main()
