
import json
from pathlib import Path

from src.face_recognition.ground_truth_loader import load_ground_truth
from src.face_recognition.accuracy_evaluator import evaluate_dataset
from src.face_recognition.accuracy_report import save_accuracy_report


def run_evaluation():
    ground_truth_path = Path("tests/data/ground_truth.csv")
    predictions_path = Path("output/predictions.json")

    if not predictions_path.exists():
        raise FileNotFoundError(
            "Prediction file not found: output/predictions.json"
        )

    ground_truth = load_ground_truth(ground_truth_path)

    with open(predictions_path, encoding="utf-8") as file:
        predictions = json.load(file)

    results = evaluate_dataset(ground_truth, predictions)

    report_path = save_accuracy_report(results)

    print("Accuracy evaluation completed.")
    print(f"Report saved to: {report_path}")
    print(json.dumps(results, indent=4))


if __name__ == "__main__":
    run_evaluation()
