
# AI Photo Finder - Accuracy Testing

## 1. Purpose

Evaluate the accuracy of bride and groom face
recognition in wedding photographs.

## 2. Initial Functional Test

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Bride only | Bride detected | Pass |
| Groom only | Groom detected | Pass |
| Both together | Both detected | Pass |

## 3. Current Status

Initial manual functional testing completed successfully.

A larger labelled dataset is required to
measure recognition accuracy scientifically.

## 4. Future Evaluation

The following metrics should be measured:

- True Positive
- False Positive
- False Negative
- Precision
- Recall
- F1 Score

## 5. Testing Requirements

- Use photographs with appropriate permission.
- Include different lighting conditions.
- Include different facial angles.
- Test group photographs.
- Test photographs with occlusion.
- Record false matches and missed matches.
- Keep all private test photographs local.

## 6. Recognition Threshold

The current similarity threshold is an initial
configuration and must be calibrated using
representative validation photographs.

## 7. Privacy

Never publish customer photographs,
reference face images or biometric embeddings.



## Automated Accuracy Evaluation

AI Photo Finder includes an automated accuracy evaluation framework.

### Components

- Ground-truth CSV loader
- Prediction format validation
- Accuracy calculation
- Precision calculation
- Recall calculation
- F1-score calculation
- JSON accuracy report generator

### Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

### Running the Evaluation

The evaluation runner expects:

- `tests/data/ground_truth.csv`
- `output/predictions.json`

Run:

```bash
python -m src.face_recognition.run_accuracy_evaluation
```

### Important

The evaluation framework must be connected to real AI predictions before its metrics represent actual face-recognition performance.

Sample test data is not evidence of real-world accuracy.
