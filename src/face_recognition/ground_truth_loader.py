
import csv
from pathlib import Path


def load_ground_truth(csv_path):
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(
            f"Ground-truth file not found: {csv_path}"
        )

    ground_truth = {}

    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "filename",
            "bride_present",
            "groom_present"
        }

        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            raise ValueError("Invalid ground-truth CSV columns.")

        for row in reader:
            filename = row["filename"].strip()

            if not filename:
                raise ValueError("Filename cannot be empty.")

            if filename in ground_truth:
                raise ValueError(f"Duplicate filename: {filename}")

            bride = row["bride_present"].strip()
            groom = row["groom_present"].strip()

            if bride not in ("0", "1") or groom not in ("0", "1"):
                raise ValueError(f"Invalid labels for {filename}")

            ground_truth[filename] = {
                "bride": int(bride),
                "groom": int(groom)
            }

    return ground_truth
