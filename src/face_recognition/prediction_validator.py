
def validate_prediction_data(ground_truth, predictions):
    if not isinstance(predictions, dict):
        raise ValueError("Predictions must be a dictionary.")

    if set(ground_truth) != set(predictions):
        missing = set(ground_truth) - set(predictions)
        extra = set(predictions) - set(ground_truth)

        raise ValueError(
            f"Dataset mismatch. Missing: {sorted(missing)}, "
            f"Extra: {sorted(extra)}"
        )

    for filename, result in predictions.items():
        if not isinstance(result, dict):
            raise ValueError(f"Invalid prediction for {filename}")

        if set(result) != {"bride", "groom"}:
            raise ValueError(f"Invalid labels for {filename}")

        for person in ("bride", "groom"):
            if type(result[person]) is not int or result[person] not in (0, 1):
                raise ValueError(
                    f"Invalid {person} prediction for {filename}"
                )

    return True
