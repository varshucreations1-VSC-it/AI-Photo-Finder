
import cv2
import argparse
import json
from pathlib import Path


def detect_faces(image_path, model_path):
    image_path = Path(image_path)
    model_path = Path(model_path)

    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")

    if not model_path.is_file():
        raise FileNotFoundError(f"YuNet model not found: {model_path}")

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read the image.")

    height, width = image.shape[:2]

    detector = cv2.FaceDetectorYN.create(
        str(model_path),
        "",
        (width, height),
        0.8,
        0.3,
        5000
    )

    _, faces = detector.detect(image)

    results = []

    if faces is not None:
        for face in faces:
            x, y, w, h = face[:4].tolist()

            results.append({
                "x": round(x, 2),
                "y": round(y, 2),
                "width": round(w, 2),
                "height": round(h, 2),
                "confidence": round(float(face[-1]), 4)
            })

    return {
        "image": image_path.name,
        "face_count": len(results),
        "faces": results
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="AI Photo Finder face detection"
    )

    parser.add_argument("--image", required=True)
    parser.add_argument("--model", required=True)

    args = parser.parse_args()

    output = detect_faces(args.image, args.model)
    print(json.dumps(output, indent=4))
