
import unittest

from src.face_recognition.accuracy_evaluator import calculate_metrics


class TestAccuracyEvaluator(unittest.TestCase):

    def test_perfect_predictions(self):
        actual = [1, 0, 1, 0]
        predicted = [1, 0, 1, 0]

        result = calculate_metrics(actual, predicted)

        self.assertEqual(result["true_positives"], 2)
        self.assertEqual(result["true_negatives"], 2)
        self.assertEqual(result["accuracy"], 1.0)
        self.assertEqual(result["precision"], 1.0)
        self.assertEqual(result["recall"], 1.0)
        self.assertEqual(result["f1_score"], 1.0)

    def test_incorrect_predictions(self):
        actual = [1, 0, 1, 0]
        predicted = [1, 1, 0, 0]

        result = calculate_metrics(actual, predicted)

        self.assertEqual(result["true_positives"], 1)
        self.assertEqual(result["false_positives"], 1)
        self.assertEqual(result["false_negatives"], 1)
        self.assertEqual(result["true_negatives"], 1)
        self.assertEqual(result["accuracy"], 0.5)

    def test_different_list_lengths(self):
        with self.assertRaises(ValueError):
            calculate_metrics([1, 0], [1])


if __name__ == "__main__":
    unittest.main()
