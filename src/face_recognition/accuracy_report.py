
import json
from pathlib import Path


def save_accuracy_report(results, output_path="output/accuracy_report.json"):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "AI Photo Finder",
        "report_type": "Face Recognition Accuracy Evaluation",
        "results": results
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return output_path
