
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



    def test_evaluate_dataset(self):
        from src.face_recognition.accuracy_evaluator import evaluate_dataset

        ground_truth = {
            "photo1.jpg": {"bride": 1, "groom": 0},
            "photo2.jpg": {"bride": 0, "groom": 1},
            "photo3.jpg": {"bride": 1, "groom": 1},
            "photo4.jpg": {"bride": 0, "groom": 0},
        }

        predictions = {
            "photo1.jpg": {"bride": 1, "groom": 0},
            "photo2.jpg": {"bride": 0, "groom": 1},
            "photo3.jpg": {"bride": 1, "groom": 0},
            "photo4.jpg": {"bride": 0, "groom": 0},
        }

        result = evaluate_dataset(ground_truth, predictions)

        self.assertEqual(result["bride"]["accuracy"], 1.0)
        self.assertEqual(result["groom"]["accuracy"], 0.75)
        self.assertEqual(result["bride"]["precision"], 1.0)
        self.assertEqual(result["groom"]["recall"], 0.5)
