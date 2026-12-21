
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
